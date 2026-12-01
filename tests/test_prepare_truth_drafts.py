"""Regression coverage for preparing project Truth without changing existing files."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


PAYLOAD = Path(__file__).resolve().parents[1] / "payload"


class PrepareTruthDraftsTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        ai_work = self.root / ".ai-work"
        self.tool = ai_work / "tooling" / "prepare_truth_drafts.py"
        self.tool.parent.mkdir(parents=True)
        for name in (self.tool.name, "_common.py"):
            shutil.copy2(PAYLOAD / "tooling" / name, self.tool.parent / name)
        self.truth = ai_work / "truth"
        shutil.copytree(PAYLOAD / "truth_templates", self.truth / "templates")
        (self.truth / "SOP_MASTER.md").write_bytes(b"Existing approved SOP\r\n")
        (self.truth / "AI_WORK_CONTRACT.md").touch()
        self.drafts = ai_work / "truth_drafts"

    def run_tool(self, name="Dự án thẻ"):
        return subprocess.run(
            [sys.executable, "-B", "-X", "utf8", str(self.tool), "--project-name", name],
            cwd=self.root, capture_output=True, encoding="utf-8",
        )

    def test_creates_two_drafts_without_altering_truth(self):
        result = self.run_tool()
        self.assertEqual(result.returncode, 0, result.stderr)
        for expected_kind, filename in (
            ("sop_master", "SOP_MASTER.md"), ("truth_doc", "AI_WORK_CONTRACT.md")
        ):
            document = (self.drafts / filename).read_bytes()
            self.assertIn("Dự án thẻ".encode("utf-8"), document)
            self.assertIn(f"\nartifact_type: {expected_kind}\n".encode(), document)
            self.assertIn(b"\nstatus: draft\n", document)
            self.assertNotIn(b"$updated_at", document)
            self.assertNotIn(b"\r\n", document)
        self.assertEqual((self.truth / "SOP_MASTER.md").read_bytes(), b"Existing approved SOP\r\n")
        self.assertEqual((self.truth / "AI_WORK_CONTRACT.md").read_bytes(), b"")

    def test_retry_preserves_an_edited_draft_and_creates_the_missing_one(self):
        self.drafts.mkdir()
        draft = self.drafts / "SOP_MASTER.md"
        draft.write_bytes(b"Draft edited by a reviewer\r\n")
        for _ in range(2):
            result = self.run_tool()
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(draft.read_bytes(), b"Draft edited by a reviewer\r\n")
        self.assertTrue((self.drafts / "AI_WORK_CONTRACT.md").is_file())

    def test_missing_template_fails_before_writing_either_draft(self):
        (self.truth / "templates" / "AI_WORK_CONTRACT_starter.md").unlink()
        result = self.run_tool()
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("AI_WORK_CONTRACT_starter.md", result.stderr)
        self.assertFalse(self.drafts.exists())

    def test_rejects_multiline_name(self):
        result = self.run_tool("Project\nstatus: active")
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertFalse(self.drafts.exists())


if __name__ == "__main__":
    unittest.main()
