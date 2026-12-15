import io
import json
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
    def test_existing_problem_1281_metadata_and_doc(self):
        root = Path(__file__).resolve().parents[1]
        metadata = dashboard._load_metadata(root / "data" / "problems.json")
        self.assertIn(
            "subtract-the-product-and-sum-of-digits-of-an-integer",
            metadata,
        )
        item = metadata["subtract-the-product-and-sum-of-digits-of-an-integer"]
        self.assertEqual(item["question_id"], 1281)
        self.assertEqual(item["title"], "Subtract the Product and Sum of Digits of an Integer")
        self.assertEqual(item["difficulty"], "Easy")
        self.assertEqual(item["topics"], ["Math"])

        outputs = dashboard.build_outputs(root, metadata)
        readme = outputs[root / "README.md"]
        doc_path = root / "1406-subtract-the-product-and-sum-of-digits-of-an-integer" / "PROBLEM.md"
        doc = outputs[doc_path]
        self.assertIn("| 1281 | [Subtract the Product and Sum of Digits of an Integer](", readme)
        self.assertIn("[Mathematics](topics/Mathematics.md) |", readme)
        self.assertIn("# 1281. Subtract the Product and Sum of Digits of an Integer", doc)
        self.assertIn("Topics:** Mathematics (LeetCode: Math)", doc)
        self.assertIn("Runtime: 0 ms", doc)
        self.assertIn("Memory: 8 MB", doc)
        self.assertIn("**AI-generated explanation based on the submitted C++ solution.**", doc)
        self.assertIn("Process each decimal digit once", doc)
        self.assertIn("## Step-by-step approach\n\n1. Initialize", doc)
        self.assertIn("| 234 | 4 | 4 | 4 | 23 |", doc)
        self.assertIn("## Time complexity\n\n`O(d)`", doc)
        self.assertIn("## Space complexity\n\n`O(1)`", doc)
        self.assertIn("## Edge cases\n\n- A one-digit input", doc)
        self.assertIn("## C++ solution", doc)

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
                "## Intuition\n\nTrack digit sum and product.\n\n"
                "## Step-by-step approach\n\nRead one digit at a time.\n\n"
                "## Dry run\n\nDigits: 1, then 2.\n\n"
                "## Time complexity\n\nO(d)\n\n"
                "## Edge cases\n\nZero digit produces a zero product.\n",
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
            self.assertIn("## Intuition\n\nTrack digit sum and product.", generated)
            self.assertIn(
                "## Step-by-step approach\n\nRead one digit at a time.",
                generated,
            )
            self.assertIn("## Dry run\n\nDigits: 1, then 2.", generated)
            self.assertIn("## Time complexity\n\nO(d)", generated)
            self.assertIn(
                "## Edge cases\n\nZero digit produces a zero product.",
                generated,
            )
            self.assertIn("](sample.cpp)", generated)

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
            self.assertIn("# 41. First Problem", outputs[root / "bad-prefix-first" / "PROBLEM.md"])
            self.assertIn("# 42. Second Problem", outputs[root / "also-wrong-prefix" / "PROBLEM.md"])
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
            self.assertIn("Problem ID:** Pending", pending_doc)
            self.assertIn("Difficulty:** Pending", pending_doc)
            self.assertIn("Topics:** Pending", pending_doc)
            self.assertIn("## Dry run\n\nPending", pending_doc)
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
            with patch.object(dashboard, "_fetch_metadata_with_retry", return_value=verified):
                retried_outputs, changed = dashboard._generate(root, allow_fetch=True)
            self.assertTrue(changed)
            self.assertIn("# 81. Sample", retried_outputs[folder / "PROBLEM.md"])
            self.assertNotIn("Pending metadata", retried_outputs[root / "README.md"])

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
        self.assertIn("git rebase", workflow)
        self.assertIn("git diff --cached --quiet", workflow)
        self.assertIn('git config user.name "github-actions[bot]"', workflow)


if __name__ == "__main__":
    unittest.main()
