#!/usr/bin/env python3
"""Build LeetCode problem documentation and topic indexes from LeetSync folders."""

from __future__ import annotations

import argparse
import html
from html.parser import HTMLParser
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


TOPICS = (
    "Mathematics",
    "Arrays",
    "Strings",
    "Hashing",
    "Two Pointers",
    "Sliding Window",
    "Binary Search",
    "Linked Lists",
    "Stacks",
    "Queues",
    "Trees",
    "Graphs",
    "Dynamic Programming",
    "Greedy",
    "Recursion",
    "Backtracking",
    "Heap",
    "Trie",
    "Bit Manipulation",
)

TOPIC_ALIASES = {
    "math": "Mathematics",
    "array": "Arrays",
    "arrays": "Arrays",
    "string": "Strings",
    "strings": "Strings",
    "hash table": "Hashing",
    "hashing": "Hashing",
    "two pointers": "Two Pointers",
    "sliding window": "Sliding Window",
    "binary search": "Binary Search",
    "linked list": "Linked Lists",
    "stack": "Stacks",
    "queue": "Queues",
    "tree": "Trees",
    "binary tree": "Trees",
    "binary search tree": "Trees",
    "graph": "Graphs",
    "dynamic programming": "Dynamic Programming",
    "greedy": "Greedy",
    "recursion": "Recursion",
    "backtracking": "Backtracking",
    "heap (priority queue)": "Heap",
    "priority queue": "Heap",
    "trie": "Trie",
    "bit manipulation": "Bit Manipulation",
}

DIFFICULTIES = ("Easy", "Medium", "Hard")
METADATA_TIMEOUT_SECONDS = 20
METADATA_MAX_ATTEMPTS = 3
METADATA_BACKOFF_SECONDS = 1
GRAPHQL_QUERY = """
query questionData($titleSlug: String!) {
  question(titleSlug: $titleSlug) {
    questionFrontendId
    questionId
    title
    titleSlug
    difficulty
    topicTags { name slug }
  }
}
"""


class DashboardError(Exception):
    """Raised when source data cannot be safely indexed."""


class _TextParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._text: list[str] = []
        self._pre: list[str] = []
        self._current_pre: list[str] | None = None
        self._items: list[str] = []
        self._current_item: list[str] | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "pre":
            self._current_pre = []
        elif tag == "li":
            self._current_item = []
        elif tag in {"br", "p", "div", "ul", "ol"}:
            self._text.append("\n")

    def handle_endtag(self, tag: str) -> None:
        if tag == "pre" and self._current_pre is not None:
            block = "".join(self._current_pre).strip()
            self._pre.append("\n".join(line.rstrip() for line in block.splitlines()))
            self._current_pre = None
        elif tag == "li" and self._current_item is not None:
            item = "".join(self._current_item).strip()
            if item:
                self._items.append(item)
            self._current_item = None
        elif tag in {"p", "div", "ul", "ol"}:
            self._text.append("\n")

    def handle_data(self, data: str) -> None:
        if self._current_pre is not None:
            self._current_pre.append(data)
        if self._current_item is not None:
            self._current_item.append(data)
        self._text.append(data)

    @property
    def text(self) -> str:
        return "".join(self._text)


def _clean_html(value: str) -> str:
    parser = _TextParser()
    parser.feed(value)
    return re.sub(r"[ \t]+\n", "\n", html.unescape(parser.text)).strip()


def parse_leetsync_readme(path: Path) -> dict[str, Any]:
    raw = path.read_text(encoding="utf-8")
    link_match = re.search(
        r"https?://leetcode\.com/problems/([a-z0-9-]+)",
        raw,
        flags=re.IGNORECASE,
    )
    if not link_match:
        raise DashboardError(f"Cannot find a canonical LeetCode problem URL in {path}")

    slug = link_match.group(1).lower()
    title_match = re.search(r"<h2\b[^>]*>(.*?)</h2>", raw, flags=re.IGNORECASE | re.DOTALL)
    title = _clean_html(title_match.group(1)) if title_match else ""
    difficulty_match = re.search(
        r"Difficulty[-: ](Easy|Medium|Hard)",
        raw,
        flags=re.IGNORECASE,
    )
    difficulty = difficulty_match.group(1).title() if difficulty_match else ""

    parser = _TextParser()
    parser.feed(raw)
    parsed_text = parser.text
    after_hr = re.split(r"<hr\s*/?>", raw, maxsplit=1, flags=re.IGNORECASE)
    body = after_hr[1] if len(after_hr) == 2 else raw
    statement_html = re.split(r"<p\b|<pre\b|<strong\b[^>]*>\s*Constraints", body, maxsplit=1, flags=re.IGNORECASE)[0]
    statement = _clean_html(statement_html)

    if not statement:
        text = _clean_html(parsed_text)
        statement = re.sub(re.escape(title), "", text, count=1).strip()

    examples = parser._pre
    constraints = parser._items
    if not title or difficulty not in DIFFICULTIES or not statement:
        raise DashboardError(f"LeetSync README has incomplete title, difficulty, or statement: {path}")

    return {
        "slug": slug,
        "readme_title": title,
        "readme_difficulty": difficulty,
        "statement": statement,
        "examples": examples,
        "constraints": constraints,
    }


def _fetch_metadata(slug: str) -> dict[str, Any]:
    payload = json.dumps(
        {"query": GRAPHQL_QUERY, "variables": {"titleSlug": slug}}
    ).encode("utf-8")
    request = urllib.request.Request(
        "https://leetcode.com/graphql/",
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "Origin": "https://leetcode.com",
            "Referer": f"https://leetcode.com/problems/{slug}/",
            "User-Agent": "LeetCode-DSA-CPP dashboard generator",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(
            request, timeout=METADATA_TIMEOUT_SECONDS
        ) as response:
            result = json.loads(response.read().decode("utf-8"))
    except (
        OSError,
        TimeoutError,
        urllib.error.URLError,
        UnicodeError,
        json.JSONDecodeError,
    ) as error:
        raise DashboardError(f"Could not retrieve public LeetCode metadata for {slug}: {error}") from error

    if not isinstance(result, dict):
        raise DashboardError(f"LeetCode returned malformed metadata for {slug}")
    data = result.get("data")
    question = data.get("question") if isinstance(data, dict) else None
    if not isinstance(question, dict) or result.get("errors"):
        raise DashboardError(f"LeetCode returned no question metadata for slug {slug}")
    try:
        raw_question_id = question.get("questionFrontendId") or question["questionId"]
        metadata = {
            "question_id": int(raw_question_id),
            "title": question["title"],
            "slug": question["titleSlug"],
            "difficulty": question["difficulty"],
            "topics": [tag["name"] for tag in question["topicTags"]],
        }
    except (KeyError, TypeError, ValueError) as error:
        raise DashboardError(f"LeetCode metadata is incomplete for {slug}: {error}") from error
    _validate_metadata(slug, metadata)
    return metadata


def _fetch_metadata_with_retry(slug: str) -> dict[str, Any]:
    last_error: DashboardError | None = None
    for attempt in range(METADATA_MAX_ATTEMPTS):
        try:
            return _fetch_metadata(slug)
        except DashboardError as error:
            last_error = error
            if attempt + 1 < METADATA_MAX_ATTEMPTS:
                time.sleep(METADATA_BACKOFF_SECONDS * (2**attempt))
    assert last_error is not None
    raise last_error


def _is_pending_metadata(metadata: dict[str, Any] | None) -> bool:
    return not metadata or metadata.get("status") == "pending" or "question_id" not in metadata


def _validate_metadata(slug: str, metadata: dict[str, Any]) -> None:
    if metadata.get("status") == "pending":
        if metadata.get("slug") != slug:
            raise DashboardError(f"Pending metadata slug mismatch for {slug}")
        return
    if metadata.get("slug") != slug:
        raise DashboardError(f"Metadata slug mismatch for {slug}")
    if (
        isinstance(metadata.get("question_id"), bool)
        or not isinstance(metadata.get("question_id"), int)
        or metadata["question_id"] < 1
    ):
        raise DashboardError(f"Invalid problem ID for {slug}")
    if (
        not isinstance(metadata.get("title"), str)
        or not metadata["title"].strip()
        or metadata.get("difficulty") not in DIFFICULTIES
    ):
        raise DashboardError(f"Incomplete title or difficulty metadata for {slug}")
    if not isinstance(metadata.get("topics"), list) or not all(
        isinstance(topic, str) and topic.strip() for topic in metadata["topics"]
    ):
        raise DashboardError(f"Invalid topic metadata for {slug}")


def _source_folders(root: Path) -> list[tuple[Path, Path]]:
    excluded = {".git", ".github", "data", "scripts", "tests", "topics", "__pycache__"}
    sources: list[tuple[Path, Path]] = []
    for folder in sorted(root.iterdir()):
        if not folder.is_dir() or folder.name in excluded:
            continue
        cpp_files = sorted(
            source
            for pattern in ("*.cpp", "*.cc", "*.cxx")
            for source in folder.glob(pattern)
        )
        if not cpp_files:
            continue
        readme = folder / "README.md"
        if not readme.is_file():
            raise DashboardError(f"Solution folder has no LeetSync README: {folder}")
        sources.append((folder, cpp_files[0]))
    return sources


def _preserved_sections(path: Path) -> dict[str, str]:
    if not path.is_file():
        return {}
    text = path.read_text(encoding="utf-8")
    sections: dict[str, str] = {}
    current: str | None = None
    lines: list[str] = []
    for line in text.splitlines():
        heading = re.match(r"^## (.+?)\s*$", line)
        if heading:
            if current:
                sections[current] = "\n".join(lines).strip()
            current = heading.group(1)
            lines = []
        elif current:
            if not line.startswith("_Source file:"):
                lines.append(line)
    if current:
        sections[current] = "\n".join(lines).strip()
    return sections


def _git_timestamp(root: Path, source: Path) -> int:
    relative = source.relative_to(root).as_posix()
    try:
        result = subprocess.run(
            ["git", "log", "-1", "--format=%ct", "--", relative],
            cwd=root,
            check=False,
            capture_output=True,
            text=True,
        )
    except OSError:
        return 0
    return int(result.stdout.strip()) if result.returncode == 0 and result.stdout.strip().isdigit() else 0


def _submission_metrics(root: Path, source: Path) -> tuple[str, str] | None:
    relative = source.relative_to(root).as_posix()
    try:
        result = subprocess.run(
            ["git", "log", "-1", "--format=%B", "--", relative],
            cwd=root,
            check=False,
            capture_output=True,
            text=True,
        )
    except OSError:
        return None
    match = re.search(
        r"Time:\s*([^|]+?)\s*\|\s*Memory:\s*([^|\n]+)",
        result.stdout,
    )
    if not match:
        return None
    runtime = match.group(1).strip()
    memory = re.sub(r"\s+-\s+LeetSync.*$", "", match.group(2).strip()).strip()
    return runtime, memory


def _section_value(
    sections: dict[str, str],
    name: str,
    default: str,
) -> str:
    existing = sections.get(name, "").strip()
    if existing and existing.lower() not in {"pending", "_pending_"}:
        return existing
    return default


def _render_problem_doc(
    root: Path,
    folder: Path,
    source: Path,
    parsed: dict[str, Any],
    metadata: dict[str, Any] | None,
) -> str:
    doc_path = folder / "PROBLEM.md"
    previous = _preserved_sections(doc_path)
    resolved = not _is_pending_metadata(metadata)
    raw_topics = metadata["topics"] if resolved else []
    topics = [_topic_display(topic) for topic in raw_topics]
    topic_text = (
        ", ".join(
            f"{display} (LeetCode: {raw})" if display != raw else raw
            for raw, display in zip(raw_topics, topics)
        )
        or "Pending"
    )
    solution = source.read_text(encoding="utf-8").rstrip()
    examples = "\n\n".join(f"```text\n{example}\n```" for example in parsed["examples"]) or "Pending"
    constraints = "\n".join(f"- `{item}`" for item in parsed["constraints"]) or "Pending"
    metrics = _submission_metrics(root, source)
    metrics_default = (
        f"Runtime: {metrics[0]}\nMemory: {metrics[1]}" if metrics else "Pending"
    )
    manual = {
        "Intuition": _section_value(previous, "Intuition", "Pending"),
        "Step-by-step approach": _section_value(previous, "Step-by-step approach", "Pending"),
        "Dry run": _section_value(previous, "Dry run", "Pending"),
        "Time complexity": _section_value(previous, "Time complexity", "Pending"),
        "Space complexity": _section_value(previous, "Space complexity", "Pending"),
        "Edge cases": _section_value(previous, "Edge cases", "Pending"),
        "Runtime and memory usage": _section_value(
            previous, "Runtime and memory usage", metrics_default
        ),
    }
    slug = parsed["slug"]
    original_link = f"https://leetcode.com/problems/{slug}/"
    if resolved:
        heading = f"# {metadata['question_id']}. {metadata['title']}"
        identity = (
            f"- **Problem ID:** {metadata['question_id']}\n"
            f"- **Title:** {metadata['title']}"
        )
        difficulty = metadata["difficulty"]
    else:
        heading = f"# Problem metadata pending — {slug}"
        identity = (
            "- **Problem ID:** Pending\n"
            "- **Title:** Pending"
            f" _(LeetSync title, unverified: {parsed['readme_title']})_"
        )
        difficulty = "Pending"

    return (
        f"{heading}\n\n"
        f"{identity}\n"
        f"- **Difficulty:** {difficulty}\n"
        f"- **Topics:** {topic_text}\n"
        f"- **Official LeetCode link:** [{slug}]({original_link})\n\n"
        f"## Problem statement\n\n{parsed['statement']}\n\n"
        f"## Examples\n\n{examples}\n\n"
        f"## Constraints\n\n{constraints}\n\n"
        f"## Intuition\n\n{manual['Intuition']}\n\n"
        f"## Step-by-step approach\n\n{manual['Step-by-step approach']}\n\n"
        f"## C++ solution\n\n```cpp\n{solution}\n```\n\n"
        f"## Dry run\n\n{manual['Dry run']}\n\n"
        f"## Time complexity\n\n{manual['Time complexity']}\n\n"
        f"## Space complexity\n\n{manual['Space complexity']}\n\n"
        f"## Edge cases\n\n{manual['Edge cases']}\n\n"
        f"## Runtime and memory usage\n\n{manual['Runtime and memory usage']}\n\n"
        f"_Source file: [`{source.name}`]({source.name})_\n"
    )


def _dashboard_timestamp(root: Path) -> str:
    readme = root / "README.md"
    if readme.is_file():
        match = re.search(
            r"^\*\*Last successful dashboard update \(UTC\):\*\* (.+)$",
            readme.read_text(encoding="utf-8"),
            flags=re.MULTILINE,
        )
        if match:
            return match.group(1).strip()
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def _timestamp_free(content: str) -> str:
    return re.sub(
        r"^\*\*Last successful dashboard update \(UTC\):\*\* .+\n?",
        "",
        content,
        count=1,
        flags=re.MULTILINE,
    )


def _topic_display(raw_topic: str) -> str:
    return TOPIC_ALIASES.get(raw_topic.strip().lower(), raw_topic.strip())


def _topic_index(topic: str, problems: list[dict[str, Any]], root: Path) -> str:
    lines = [
        f"# {topic}",
        "",
        "[Back to the dashboard](../README.md)",
        "",
    ]
    relevant = [problem for problem in problems if topic in problem["topics"]]
    if not relevant:
        lines.extend(["_No solved problems in this topic yet._", ""])
    else:
        lines.extend(
            [
                "| # | Problem | Difficulty | Documentation | C++ solution |",
                "|---:|---|---|---|---|",
            ]
        )
        for problem in relevant:
            doc = problem["folder"] / "PROBLEM.md"
            source = problem["source"]
            doc_link = Path("..") / doc.relative_to(root)
            source_link = Path("..") / source.relative_to(root)
            lines.append(
                f"| {problem['metadata']['question_id']} | "
                f"[{problem['metadata']['title']}]({doc_link.as_posix()}) | "
                f"{problem['metadata']['difficulty']} | "
                f"[Docs]({doc_link.as_posix()}) | "
                f"[C++](<{source_link.as_posix()}>) |"
            )
        lines.append("")
    return "\n".join(lines)


def _dashboard(
    problems: list[dict[str, Any]],
    pending: list[dict[str, Any]],
    updated_at: str,
) -> str:
    counts = {difficulty: 0 for difficulty in DIFFICULTIES}
    topic_counts = {topic: 0 for topic in TOPICS}
    for problem in problems:
        counts[problem["metadata"]["difficulty"]] += 1
        for topic in set(problem["topics"]):
            topic_counts[topic] += 1
    solved_badge = (
        f"solved-{len(problems)}"
        if not pending
        else f"verified-{len(problems)}"
    )

    lines = [
        "# LeetCode DSA — C++",
        "",
        "Accepted C++ solutions synced by LeetSync, indexed by verified LeetCode metadata.",
        "Original LeetSync folders and solution files remain in place.",
        "",
        f"![Verified](https://img.shields.io/badge/{solved_badge}-brightgreen?style=flat-square)",
        f"![Easy](https://img.shields.io/badge/Easy-{counts['Easy']}-brightgreen?style=flat-square)",
        f"![Medium](https://img.shields.io/badge/Medium-{counts['Medium']}-orange?style=flat-square)",
        f"![Hard](https://img.shields.io/badge/Hard-{counts['Hard']}-red?style=flat-square)",
        f"![Metadata pending](https://img.shields.io/badge/metadata%20pending-{len(pending)}-lightgrey?style=flat-square)",
        "",
        "## Statistics",
        "",
        "| Verified solved | Easy | Medium | Hard | Metadata pending |",
        "|---:|---:|---:|---:|---:|",
        f"| **{len(problems)}** | {counts['Easy']} | {counts['Medium']} | {counts['Hard']} | {len(pending)} |",
        "",
        (
            "The verified total is exact."
            if not pending
            else "The exact total is unavailable until pending problem metadata is verified; pending submissions are excluded from difficulty and topic counts."
        ),
        "",
        "## Topic index",
        "",
        "| Topic | Problems | Topic | Problems |",
        "|---|---:|---|---:|",
    ]
    for index in range(0, len(TOPICS), 2):
        left = TOPICS[index]
        right = TOPICS[index + 1] if index + 1 < len(TOPICS) else None
        right_label = f"[{right}](topics/{right.replace(' ', '%20')}.md)" if right else ""
        right_count = topic_counts[right] if right else ""
        lines.append(
            f"| [{left}](topics/{left.replace(' ', '%20')}.md) | {topic_counts[left]} | "
            f"{right_label} | {right_count} |"
        )
    lines.extend(["", "## Recently solved", ""])
    recent = sorted(
        problems,
        key=lambda problem: (
            problem["timestamp"],
            problem["metadata"]["question_id"],
        ),
        reverse=True,
    )[:10]
    if recent:
        lines.extend(
            [
                "| # | Problem | Difficulty | Topics | Solution |",
                "|---:|---|---|---|---|",
            ]
        )
        for problem in recent:
            metadata = problem["metadata"]
            doc = f"{problem['folder'].name}/PROBLEM.md"
            source = f"{problem['folder'].name}/{problem['source'].name}"
            topic_names = ", ".join(problem["topics"]) or "Pending"
            lines.append(
                f"| {metadata['question_id']} | [{metadata['title']}]({doc}) | "
                f"{metadata['difficulty']} | {topic_names} | [C++](<{source}>) |"
            )
        lines.append("")
    else:
        lines.extend(["_No solutions indexed yet._", ""])
    if pending:
        lines.extend(
            [
                "## Pending metadata",
                "",
                "These solution folders are preserved and retried on subsequent runs. Their IDs, titles, difficulty, and topics are not assumed.",
                "",
                "| LeetSync title (unverified) | Problem ID | Difficulty | Topics | Solution |",
                "|---|---:|---|---|---|",
            ]
        )
        for problem in pending:
            title = problem["parsed"]["readme_title"]
            doc = f"{problem['folder'].name}/PROBLEM.md"
            source = f"{problem['folder'].name}/{problem['source'].name}"
            lines.append(
                f"| [{title} — metadata pending]({doc}) | Pending | Pending | Pending | [C++](<{source}>) |"
            )
        lines.append("")
    lines.extend(
        [
            f"**Last successful dashboard update (UTC):** {updated_at}",
            "",
            "## Repository notes",
            "",
            "- Problem IDs, titles, difficulty, and topic tags are counted only after metadata is verified and cached.",
            "- Pending entries retry on solution pushes, manual runs, and the daily reconciliation.",
            "- Workflow commits use the GitHub Actions bot identity and are created only when generated content changes.",
            "",
        ]
    )
    return "\n".join(lines)


def build_outputs(root: Path, metadata_by_slug: dict[str, dict[str, Any]]) -> dict[Path, str]:
    source_records: list[dict[str, Any]] = []
    for folder, source in _source_folders(root):
        parsed = parse_leetsync_readme(folder / "README.md")
        slug = parsed["slug"]
        metadata = metadata_by_slug.get(slug)
        if metadata is not None:
            _validate_metadata(slug, metadata)
        source_records.append(
            {
                "folder": folder,
                "source": source,
                "parsed": parsed,
                "metadata": metadata,
                "timestamp": _git_timestamp(root, source),
                "topics": sorted(
                    {
                        _topic_display(topic)
                        for topic in (metadata or {}).get("topics", [])
                        if _topic_display(topic) in TOPICS
                    }
                ),
            }
        )

    by_id: dict[int, dict[str, Any]] = {}
    pending_by_slug: dict[str, dict[str, Any]] = {}
    for problem in source_records:
        metadata = problem["metadata"]
        slug = problem["parsed"]["slug"]
        if _is_pending_metadata(metadata):
            previous = pending_by_slug.get(slug)
            if not previous or problem["folder"].as_posix() < previous["folder"].as_posix():
                pending_by_slug[slug] = problem
            continue
        question_id = metadata["question_id"]
        previous = by_id.get(question_id)
        if previous and previous["metadata"]["slug"] != metadata["slug"]:
            raise DashboardError(
                f"Problem ID {question_id} maps to multiple slugs: "
                f"{previous['metadata']['slug']} and {metadata['slug']}"
            )
        if not previous or problem["folder"].as_posix() < previous["folder"].as_posix():
            by_id[question_id] = problem
    problems = sorted(by_id.values(), key=lambda problem: problem["metadata"]["question_id"])
    pending = sorted(
        pending_by_slug.values(),
        key=lambda problem: (problem["timestamp"], problem["parsed"]["slug"]),
        reverse=True,
    )

    outputs: dict[Path, str] = {}
    for problem in [*problems, *pending]:
        outputs[problem["folder"] / "PROBLEM.md"] = _render_problem_doc(
            root,
            problem["folder"],
            problem["source"],
            problem["parsed"],
            problem["metadata"],
        )
    for topic in TOPICS:
        outputs[root / "topics" / f"{topic}.md"] = _topic_index(topic, problems, root)
    timestamp = _dashboard_timestamp(root)
    outputs[root / "README.md"] = _dashboard(problems, pending, timestamp)

    readme_path = root / "README.md"
    content_changed = not readme_path.is_file()
    if readme_path.is_file():
        existing_readme = readme_path.read_text(encoding="utf-8")
        content_changed = _timestamp_free(existing_readme) != _timestamp_free(
            outputs[readme_path]
        )
    content_changed = content_changed or any(
        not path.is_file() or path.read_text(encoding="utf-8") != content
        for path, content in outputs.items()
        if path != readme_path
    )
    if content_changed:
        timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        outputs[readme_path] = _dashboard(problems, pending, timestamp)
    return outputs


def _load_metadata(path: Path) -> dict[str, dict[str, Any]]:
    if not path.exists():
        return {}
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise DashboardError(f"Could not read metadata cache {path}: {error}") from error
    if not isinstance(value, dict):
        raise DashboardError(f"Metadata cache must contain an object: {path}")
    for slug, metadata in value.items():
        if not isinstance(metadata, dict):
            raise DashboardError(f"Invalid metadata entry for {slug}")
        _validate_metadata(slug, metadata)
    return value


def _write_metadata(path: Path, metadata: dict[str, dict[str, Any]]) -> None:
    _write_text_atomically(
        path,
        json.dumps(metadata, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
    )


def _write_text_atomically(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=path.parent,
            prefix=f".{path.name}.",
            suffix=".tmp",
            delete=False,
        ) as temporary_file:
            temporary_path = Path(temporary_file.name)
            temporary_file.write(content)
            temporary_file.flush()
            os.fsync(temporary_file.fileno())
        os.replace(temporary_path, path)
    finally:
        if temporary_path is not None and temporary_path.exists():
            temporary_path.unlink()


def _generate(root: Path, allow_fetch: bool) -> tuple[dict[Path, str], bool]:
    metadata_path = root / "data" / "problems.json"
    metadata = _load_metadata(metadata_path)
    metadata_changed = False
    for folder, _source in _source_folders(root):
        parsed = parse_leetsync_readme(folder / "README.md")
        slug = parsed["slug"]
        if not _is_pending_metadata(metadata.get(slug)):
            continue
        if not allow_fetch:
            if slug not in metadata:
                metadata[slug] = {"slug": slug, "status": "pending"}
            continue
        try:
            metadata[slug] = _fetch_metadata_with_retry(slug)
            metadata_changed = True
        except DashboardError as error:
            print(f"warning: metadata remains pending for {slug}: {error}", file=sys.stderr)
            if slug not in metadata:
                metadata[slug] = {"slug": slug, "status": "pending"}
                metadata_changed = True
    outputs = build_outputs(root, metadata)
    if metadata_changed:
        _write_metadata(metadata_path, metadata)
    return outputs, metadata_changed


def _write_outputs(outputs: dict[Path, str], check: bool) -> bool:
    changed = False
    ordered_outputs = sorted(outputs.items(), key=lambda item: item[0].name == "README.md")
    for path, content in ordered_outputs:
        if path.is_file() and path.read_text(encoding="utf-8") == content:
            continue
        changed = True
        if check:
            print(f"Out of date: {path}", file=sys.stderr)
        else:
            _write_text_atomically(path, content)
    return changed


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--update", action="store_true", help="fetch missing public metadata and write generated files")
    mode.add_argument("--check", action="store_true", help="check that generated files are current")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    try:
        outputs, _metadata_added = _generate(root, allow_fetch=args.update)
        changed = _write_outputs(outputs, check=args.check)
    except DashboardError as error:
        print(f"dashboard error: {error}", file=sys.stderr)
        return 1
    if args.check and changed:
        return 1
    if not args.check:
        print("Dashboard and topic indexes are up to date." if not changed else "Dashboard and topic indexes updated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
