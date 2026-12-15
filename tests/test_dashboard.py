import io
import json
import os
from pathlib import Path
import tempfile
import unittest
import sys
from unittest.mock import call, patch

sys_path = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(sys_path / "scripts"))
import leetcode_dashboard as dashboard


def add_solution(root, folder_name, slug, title, source="class Solution {};"):
    folder = root / folder_name
    folder.mkdir(parents=True)
    (folder / "README.md").write_text(
        f'<h2><a href="https://leetcode.com/problems/{slug}">{title}</a></h2>'
        '<img src="Difficulty-Easy" /><hr>A sample statement.'
        "<p><strong class=\"example\">Example 1:</strong></p>"
        "<pre>Input: n = 1\nOutput: 1</pre>"
        "<p><strong>Constraints:</strong></p><ul><li>1 &lt;= n &lt;= 10</li></ul>",
        encoding="utf-8",
    )
    source_path = folder / "solution.cpp"
    source_path.write_text(source, encoding="utf-8")
    return folder, source_path


class DashboardTests(unittest.TestCase):
    def test_internal_id_folder_uses_frontend_id_and_template(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            add_solution(
                root,
                "1406-subtract-the-product-and-sum-of-digits-of-an-integer",
                "subtract-the-product-and-sum-of-digits-of-an-integer",
                "1406. Subtract the Product and Sum of Digits of an Integer",
                source="class Solution {\npublic:\n    int subtractProductAndSum(int n) { return 0; }\n};\n",
            )
            metadata = {
                "subtract-the-product-and-sum-of-digits-of-an-integer": {
                    "question_id": 1281,
                    "title": "Subtract the Product and Sum of Digits of an Integer",
                    "slug": "subtract-the-product-and-sum-of-digits-of-an-integer",
                    "difficulty": "Easy",
                    "topics": ["Math"],
                }
            }
            outputs = dashboard.build_outputs(root, metadata)
            readme = outputs[root / "README.md"]
            math_index = outputs[root / "topics" / "Mathematics.md"]
            doc_path = root / "1406-subtract-the-product-and-sum-of-digits-of-an-integer" / "PROBLEM.md"
            doc = outputs[doc_path]
            self.assertIn("| **1** | 1 | 0 | 0 | 0 |", readme)
            self.assertIn("| 1281 | [Subtract the Product and Sum of Digits of an Integer](", math_index)
            self.assertIn("# Intuition", doc)
            self.assertIn("# Approach", doc)
            self.assertIn("# Complexity", doc)
            self.assertIn("- Time complexity:", doc)
            self.assertIn("- Space complexity:", doc)
            self.assertIn("# Code", doc)
            self.assertIn("int subtractProductAndSum(int n)", doc)
            self.assertNotIn("Pending", doc)
            self.assertNotIn("Dry run", doc)
            self.assertNotIn("Edge cases", doc)
            self.assertNotIn("Runtime and memory usage", doc)

    def test_empty_repository_generates_valid_dashboard(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            outputs, changed = dashboard._generate(root, allow_fetch=False)
            self.assertFalse(changed)
            readme = outputs[root / "README.md"]
            self.assertIn("| **0** | 0 | 0 | 0 | 0 |", readme)
            self.assertIn("_No solutions indexed yet._", readme)
            dashboard._write_outputs(outputs, check=False)
            self.assertFalse(dashboard._write_outputs(dashboard.build_outputs(root, {}), check=True))

    def test_scaling_fixtures_1_24_25_50_100_500_1000_problems(self):
        difficulties = ("Easy", "Medium", "Hard")
        topics = ("Array", "Hash Table", "Math")
        for count in (1, 24, 25, 50, 100, 500, 1000):
            with self.subTest(problem_count=count):
                with tempfile.TemporaryDirectory() as temporary:
                    root = Path(temporary)
                    metadata = {}
                    expected_counts = {d: 0 for d in difficulties}
                    for index in range(1, count + 1):
                        slug = f"problem-{index}"
                        difficulty = difficulties[(index - 1) % len(difficulties)]
                        topic = topics[(index - 1) % len(topics)]
                        expected_counts[difficulty] += 1
                        folder_name = f"{index:04d}-{slug}"
                        _, source = add_solution(root, folder_name, slug, f"{index}. Problem {index}")
                        os.utime(source, (1_700_000_000 + index * 60, 1_700_000_000 + index * 60))
                        metadata[slug] = {
                            "question_id": index,
                            "title": f"Problem {index}",
                            "slug": slug,
                            "difficulty": difficulty,
                            "topics": [topic],
                        }
                    outputs = dashboard.build_outputs(root, metadata)
                    readme = outputs[root / "README.md"]
                    self.assertIn(
                        f"| **{count}** | {expected_counts['Easy']} | {expected_counts['Medium']} | {expected_counts['Hard']} | 0 |",
                        readme,
                    )
                    recent_section = readme.split("## Recently solved")[1].split("**Last successful")[0]
                    recent_rows = [line for line in recent_section.splitlines() if line.startswith("| ") and not line.startswith("| # ")]
                    self.assertEqual(len(recent_rows), min(10, count))
                    self.assertTrue(recent_rows[0].startswith(f"| {count} |"))
                    dashboard._write_outputs(outputs, check=False)
                    self.assertFalse(dashboard._write_outputs(dashboard.build_outputs(root, metadata), check=True))

    def test_leading_zero_and_multiple_extension_formats(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            # Leading zero folder with LeetHub v3 style
            f1 = root / "0258-add-digits"
            f1.mkdir()
            (f1 / "README.md").write_text(
                '<h2><a href="https://leetcode.com/problems/add-digits">258. Add Digits</a></h2><h3>Easy</h3><hr><p>Add digits.</p>',
                encoding="utf-8",
            )
            (f1 / "0258-add-digits.cpp").write_text("class Solution {};", encoding="utf-8")

            # Internal ID vs Frontend ID folder with .cc extension and markdown README
            f2 = root / "1992-find-all-groups-of-farmland"
            f2.mkdir()
            (f2 / "README.md").write_text(
                "# [2103. Find All Groups of Farmland](https://leetcode.com/problems/find-all-groups-of-farmland)\n**Medium**\n",
                encoding="utf-8",
            )
            (f2 / "solution.cc").write_text("class Solution {};", encoding="utf-8")

            metadata = {
                "add-digits": {
                    "question_id": 258,
                    "title": "Add Digits",
                    "slug": "add-digits",
                    "difficulty": "Easy",
                    "topics": ["Math"],
                },
                "find-all-groups-of-farmland": {
                    "question_id": 1992,
                    "title": "Find All Groups of Farmland",
                    "slug": "find-all-groups-of-farmland",
                    "difficulty": "Medium",
                    "topics": ["Array"],
                },
            }
            outputs = dashboard.build_outputs(root, metadata)
            readme = outputs[root / "README.md"]
            self.assertIn("| **2** | 1 | 1 | 0 | 0 |", readme)
            self.assertIn("| 258 | [Add Digits](0258-add-digits/PROBLEM.md)", readme)
            self.assertIn("| 1992 | [Find All Groups of Farmland](1992-find-all-groups-of-farmland/PROBLEM.md)", readme)

    def test_same_day_and_different_day_chronological_ordering(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            _, s1 = add_solution(root, "1-first", "first", "First")
            _, s2 = add_solution(root, "2-second", "second", "Second")
            _, s3 = add_solution(root, "3-third", "third", "Third")
            os.utime(s1, (1_700_000_100, 1_700_000_100))
            os.utime(s2, (1_700_000_200, 1_700_000_200))
            os.utime(s3, (1_700_100_000, 1_700_100_000))
            metadata = {
                "first": {"question_id": 1, "title": "First", "slug": "first", "difficulty": "Easy", "topics": ["Math"]},
                "second": {"question_id": 2, "title": "Second", "slug": "second", "difficulty": "Easy", "topics": ["Math"]},
                "third": {"question_id": 3, "title": "Third", "slug": "third", "difficulty": "Easy", "topics": ["Math"]},
            }
            readme = dashboard.build_outputs(root, metadata)[root / "README.md"]
            pos_3 = readme.index("| 3 | [Third]")
            pos_2 = readme.index("| 2 | [Second]")
            pos_1 = readme.index("| 1 | [First]")
            self.assertTrue(pos_3 < pos_2 < pos_1)

    def test_duplicate_solution_folders_count_once(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            metadata = {
                "subtract-the-product-and-sum-of-digits-of-an-integer": {
                    "question_id": 1281,
                    "title": "Subtract the Product and Sum of Digits of an Integer",
                    "slug": "subtract-the-product-and-sum-of-digits-of-an-integer",
                    "difficulty": "Easy",
                    "topics": ["Math"],
                }
            }
            for folder_name in ("111-one", "999-duplicate"):
                folder = root / folder_name
                folder.mkdir()
                (folder / "README.md").write_text(
                    '<h2><a href="https://leetcode.com/problems/subtract-the-product-and-sum-of-digits-of-an-integer">'
                    "Subtract the Product and Sum of Digits of an Integer</a></h2>"
                    '<img src="Difficulty-Easy" /><hr>Given an integer n, return a result.',
                    encoding="utf-8",
                )
                (folder / "solution.cpp").write_text("class Solution {};", encoding="utf-8")
            outputs = dashboard.build_outputs(root, metadata)
            self.assertIn("| **1** | 1 | 0 | 0 |", outputs[root / "README.md"])
            math_index = outputs[root / "topics" / "Mathematics.md"]
            self.assertEqual(math_index.count("| 1281 |"), 1)
            self.assertIn("111-one/PROBLEM.md", math_index)
            self.assertNotIn("999-duplicate/PROBLEM.md", math_index)
            dashboard._write_outputs(outputs, check=False)
            repeated_outputs = dashboard.build_outputs(root, metadata)
            self.assertFalse(dashboard._write_outputs(repeated_outputs, check=True))

    def test_manual_explanations_survive_regeneration(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            folder = root / "1-sample"
            folder.mkdir()
            source = folder / "sample.cpp"
            source.write_text("class Solution {};", encoding="utf-8")
            readme = folder / "README.md"
            readme.write_text(
                '<h2><a href="https://leetcode.com/problems/sample">Sample</a></h2>'
                '<img src="Difficulty-Easy" /><hr>A sample statement.',
                encoding="utf-8",
            )
            path = folder / "PROBLEM.md"
            path.write_text(
                "# Intuition\n\nTrack digit sum and product.\n\n"
                "# Approach\n\nRead one digit at a time.\n\n"
                "# Complexity\n\n- Time complexity: `O(d)`\n- Space complexity: `O(1)`\n\n"
                "# Code\n\n```cpp\nclass Solution {};\n```\n",
                encoding="utf-8",
            )
            parsed = dashboard.parse_leetsync_readme(readme)
            metadata = {
                "question_id": 1,
                "title": "Sample",
                "slug": "sample",
                "difficulty": "Easy",
                "topics": ["Math"],
            }
            generated = dashboard._render_problem_doc(
                root, folder, source, parsed, metadata
            )
            self.assertIn("# Intuition\n\nTrack digit sum and product.", generated)
            self.assertIn("# Approach\n\nRead one digit at a time.", generated)
            self.assertIn(
                "# Complexity\n\n- Time complexity: `O(d)`\n- Space complexity: `O(1)`",
                generated,
            )
            self.assertIn("# Code\n\n```cpp\nclass Solution {};\n```", generated)

    def test_new_and_multiple_solutions_are_added_from_metadata(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            first = "first-problem"
            second = "second-problem"
            add_solution(root, "bad-prefix-first", first, "First Problem")
            add_solution(root, "also-wrong-prefix", second, "Second Problem")
            metadata = {
                first: {
                    "question_id": 41,
                    "title": "First Problem",
                    "slug": first,
                    "difficulty": "Easy",
                    "topics": ["Math"],
                },
                second: {
                    "question_id": 42,
                    "title": "Second Problem",
                    "slug": second,
                    "difficulty": "Medium",
                    "topics": ["Array"],
                },
            }
            with patch.object(
                dashboard,
                "_fetch_metadata_with_retry",
                side_effect=lambda slug: metadata[slug],
            ):
                outputs, changed = dashboard._generate(root, allow_fetch=True)
            self.assertTrue(changed)
            self.assertIn("| **2** | 1 | 1 | 0 | 0 |", outputs[root / "README.md"])
            self.assertIn("# Intuition", outputs[root / "bad-prefix-first" / "PROBLEM.md"])
            self.assertIn("# Code", outputs[root / "also-wrong-prefix" / "PROBLEM.md"])
            self.assertEqual(
                set(json.loads((root / "data" / "problems.json").read_text())),
                {first, second},
            )

    def test_updated_solution_is_reflected_in_generated_document(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            folder, source = add_solution(root, "1-sample", "sample", "Sample")
            metadata = {
                "sample": {
                    "question_id": 1,
                    "title": "Sample",
                    "slug": "sample",
                    "difficulty": "Easy",
                    "topics": ["Math"],
                }
            }
            first_doc = dashboard.build_outputs(root, metadata)[folder / "PROBLEM.md"]
            source.write_text("class Solution { int answer = 2; };", encoding="utf-8")
            second_doc = dashboard.build_outputs(root, metadata)[folder / "PROBLEM.md"]
            self.assertNotEqual(first_doc, second_doc)
            self.assertIn("int answer = 2;", second_doc)

    def test_unavailable_metadata_is_pending_and_retried_later(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            folder, _source = add_solution(root, "1406-wrong-prefix", "sample", "Sample")
            with (
                patch.object(
                    dashboard,
                    "_fetch_metadata",
                    side_effect=dashboard.DashboardError("offline"),
                ) as fetch,
                patch.object(dashboard.time, "sleep") as sleep,
            ):
                outputs, changed = dashboard._generate(root, allow_fetch=True)
            self.assertTrue(changed)
            self.assertEqual(fetch.call_count, dashboard.METADATA_MAX_ATTEMPTS)
            self.assertEqual(sleep.call_args_list, [call(1), call(2)])
            pending_doc = outputs[folder / "PROBLEM.md"]
            self.assertIn("# Intuition", pending_doc)
            self.assertIn("# Complexity", pending_doc)
            self.assertNotIn("Pending", pending_doc)
            self.assertIn("exact total is unavailable", outputs[root / "README.md"])
            cached = json.loads((root / "data" / "problems.json").read_text())
            self.assertEqual(cached["sample"], {"slug": "sample", "status": "pending"})

            dashboard._write_outputs(outputs, check=False)
            verified = {
                "question_id": 81,
                "title": "Sample",
                "slug": "sample",
                "difficulty": "Easy",
                "topics": ["Math"],
            }
            with patch.object(dashboard, "_fetch_metadata_with_retry", return_value=dict(verified)):
                retried_outputs, changed = dashboard._generate(root, allow_fetch=True)
            self.assertTrue(changed)
            self.assertIn("# Code", retried_outputs[folder / "PROBLEM.md"])
            self.assertNotIn("Pending metadata", retried_outputs[root / "README.md"])
            recovered_cache = json.loads((root / "data" / "problems.json").read_text())["sample"]
            self.assertIn("uploaded_at", recovered_cache)
            self.assertIn("recovered_at", recovered_cache)
            self.assertNotIn("submitted_at", recovered_cache)

            # Repeated run with unchanged data produces no changes and preserves timestamp
            dashboard._write_outputs(retried_outputs, check=False)
            repeated_outputs, repeated_changed = dashboard._generate(root, allow_fetch=True)
            self.assertFalse(repeated_changed)
            self.assertFalse(dashboard._write_outputs(repeated_outputs, check=True))

    def test_failed_dashboard_replacement_preserves_previous_readme(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            readme = root / "README.md"
            readme.write_text("Previously valid dashboard\n", encoding="utf-8")
            topic_index = root / "topics" / "Mathematics.md"
            outputs = {
                readme: "New dashboard\n",
                topic_index: "New topic index\n",
            }
            original_replace = dashboard.os.replace

            def fail_readme_replace(source, destination):
                if Path(destination) == readme:
                    raise OSError("simulated disk failure")
                original_replace(source, destination)

            with patch.object(dashboard.os, "replace", side_effect=fail_readme_replace):
                with self.assertRaisesRegex(OSError, "simulated disk failure"):
                    dashboard._write_outputs(outputs, check=False)

            self.assertEqual(readme.read_text(encoding="utf-8"), "Previously valid dashboard\n")
            self.assertEqual(topic_index.read_text(encoding="utf-8"), "New topic index\n")
            self.assertEqual(list(root.rglob("*.tmp")), [])

    def test_metadata_request_uses_timeout_and_parses_official_fields(self):
        response = {
            "data": {
                "question": {
                    "questionId": "70",
                    "title": "Climbing Stairs",
                    "titleSlug": "climbing-stairs",
                    "difficulty": "Easy",
                    "topicTags": [{"name": "Dynamic Programming"}],
                }
            }
        }
        with patch.object(
            dashboard.urllib.request,
            "urlopen",
            return_value=io.BytesIO(json.dumps(response).encode()),
        ) as urlopen:
            metadata = dashboard._fetch_metadata("climbing-stairs")
        self.assertEqual(metadata["question_id"], 70)
        self.assertEqual(metadata["topics"], ["Dynamic Programming"])
        self.assertEqual(
            urlopen.call_args.kwargs["timeout"],
            dashboard.METADATA_TIMEOUT_SECONDS,
        )

    def test_metadata_request_prefers_frontend_question_id(self):
        response = {
            "data": {
                "question": {
                    "questionFrontendId": "1342",
                    "questionId": "1444",
                    "title": "Number of Steps to Reduce a Number to Zero",
                    "titleSlug": "number-of-steps-to-reduce-a-number-to-zero",
                    "difficulty": "Easy",
                    "topicTags": [{"name": "Math"}, {"name": "Bit Manipulation"}],
                }
            }
        }
        with patch.object(
            dashboard.urllib.request,
            "urlopen",
            return_value=io.BytesIO(json.dumps(response).encode()),
        ):
            metadata = dashboard._fetch_metadata("number-of-steps-to-reduce-a-number-to-zero")
        self.assertEqual(metadata["question_id"], 1342)

    def test_reconciliation_workflow_serializes_pushes_and_has_scheduled_reconciliation(self):
        root = Path(__file__).resolve().parents[1]
        workflow = (root / ".github" / "workflows" / "update-dashboard.yml").read_text()
        self.assertIn('cron: "17 */6 * * *"', workflow)
        self.assertIn("push:\n    branches:\n      - main", workflow)
        self.assertNotIn("paths-ignore:", workflow)
        self.assertIn("workflow_dispatch:", workflow)
        self.assertIn("concurrency:", workflow)
        self.assertIn("cancel-in-progress: false", workflow)
        self.assertIn("ref: ${{ github.ref }}", workflow)
        self.assertIn("git reset --hard", workflow)
        self.assertIn('git commit -m "chore(dashboard): update problem statistics"', workflow)
        self.assertIn("git diff --cached --quiet", workflow)
        self.assertIn('git config user.name "github-actions[bot]"', workflow)


if __name__ == "__main__":
    unittest.main()
