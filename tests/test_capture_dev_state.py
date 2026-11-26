import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


TOOL = Path(__file__).resolve().parents[1] / "payload/tooling/capture_dev_state.py"


class TestDevelopmentState(unittest.TestCase):
    def setUp(self):
        parent = Path(tempfile.gettempdir()).resolve()
        temp = tempfile.TemporaryDirectory(dir=parent, prefix="aiws-state-")
        self.root = Path(temp.name).resolve()
        self.assertEqual(self.root.parent, parent)
        self.assertTrue(self.root.name.startswith("aiws-state-"))
        self.addCleanup(temp.cleanup)
        self.git("init", "-q")
        (self.root / "src").mkdir()
        (self.root / "src/value.txt").write_bytes(b"baseline\n")
        (self.root / "notes.txt").write_bytes(b"notes\n")
        (self.root / ".gitignore").write_bytes(b"evidence/\n")
        self.git("add", ".")
        self.commit()
        (self.root / "evidence").mkdir()
        self.before = self.root / "evidence/before.json"

    def git(self, *args):
        return subprocess.run(["git", "-C", str(self.root), *args], capture_output=True, check=True)

    def commit(self):
        self.git("-c", "user.name=AIWS fixture", "-c", "user.email=fixture@example.test",
                 "-c", "commit.gpgsign=false", "-c", "core.hooksPath=unused-fixture-hooks",
                 "commit", "-qm", "fixture")

    def capture(self, *args, expected=0):
        result = subprocess.run(
            [sys.executable, "-B", str(TOOL), "--repo", str(self.root), *args],
            capture_output=True, encoding="utf-8", errors="replace",
        )
        self.assertEqual(result.returncode, expected, result.stderr)
        return json.loads(result.stdout) if result.stdout else result.stderr

    def save(self, *args):
        state = self.capture(*args)
        self.before.write_text(json.dumps(state), encoding="utf-8")
        return state

    def test_unchanged_state_with_ignored_evidence(self):
        original = self.save()
        self.before.write_text(json.dumps(original), encoding="utf-16")
        (self.root / "evidence/test.log").write_bytes(b"PASS\n")
        self.assertTrue(self.capture("--compare", str(self.before))["matches"])

    def test_scope_and_untracked_edits(self):
        self.save("--path", "src")
        (self.root / "notes.txt").write_bytes(b"outside scope\n")
        self.assertTrue(self.capture("--path", "src", "--compare", str(self.before))["matches"])
        extra = self.root / "src/new-test.txt"
        extra.write_bytes(b"new fixture\n")
        new_state = self.capture("--path", "src", "--compare", str(self.before), expected=1)
        self.assertFalse(new_state["matches"])
        self.assertEqual(new_state["untracked_files"], 1)
        extra.unlink()
        (self.root / "src/value.txt").write_bytes(b"changed worktree only\n")
        self.assertFalse(self.capture("--path", "src", "--compare", str(self.before), expected=1)["matches"])

    def test_changes_in_the_index_with_identical_working_bytes(self):
        original = self.save("--path", "src")
        path = self.root / "src/value.txt"
        path.write_bytes(b"staged state\n")
        self.git("add", "src/value.txt")
        path.write_bytes(b"baseline\n")
        current = self.capture("--path", "src", "--compare", str(self.before), expected=1)
        self.assertEqual(current["worktree_sha256"], original["worktree_sha256"])
        self.assertNotEqual(current["index_sha256"], original["index_sha256"])

    def test_baseline_path_can_be_deleted_from_index_and_worktree(self):
        self.save("--path", "src/value.txt")
        self.git("rm", "-q", "src/value.txt")
        current = self.capture("--path", "src/value.txt", "--compare", str(self.before), expected=1)
        self.assertEqual(current["tracked_files"], 0)

    def test_new_head_invalidates_the_old_evidence(self):
        original = self.save("--path", "src")
        (self.root / "notes.txt").write_bytes(b"new commit outside scope\n")
        self.git("add", "notes.txt")
        self.commit()
        current = self.capture("--path", "src", "--compare", str(self.before), expected=1)
        self.assertNotEqual(current["head"], original["head"])
        self.assertEqual(current["worktree_sha256"], original["worktree_sha256"])

    def test_invalid_paths_and_saved_record(self):
        self.assertIn("relative", self.capture("--path", "../outside", expected=2))
        self.assertIn("matches no captured files", self.capture("--path", "missing.txt", expected=2))
        self.before.write_text("[]", encoding="utf-8")
        self.assertIn("Invalid", self.capture("--compare", str(self.before), expected=2))


if __name__ == "__main__":
    unittest.main(verbosity=2)
