import os
from pathlib import Path
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
CHECK_SCRIPT = ROOT / "scripts" / "ci" / "check-pr-evidence.sh"
WORKFLOW = ROOT / ".github" / "workflows" / "mojad-design-first.yml"


class PrEvidenceInputTests(unittest.TestCase):
    def run_check(self, body):
        env = os.environ.copy()
        env["PR_BODY"] = body
        return subprocess.run(
            ["bash", str(CHECK_SCRIPT)],
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )

    def test_requires_existing_evidence_terms(self):
        self.assertEqual(self.run_check("No details provided").returncode, 1)
        self.assertEqual(self.run_check("EVIDENCE: reviewed").returncode, 0)

    def test_shell_metacharacters_are_not_executed(self):
        with tempfile.TemporaryDirectory() as directory:
            marker = Path(directory) / "command-ran"
            body = (
                f"body with quotes ' \" ; $(touch {marker}) "
                f"`touch {marker}`"
            )

            result = self.run_check(body)

            self.assertEqual(result.returncode, 1)
            self.assertFalse(marker.exists())

    def test_workflow_passes_body_as_environment_data(self):
        workflow = WORKFLOW.read_text()

        self.assertIn("PR_BODY: ${{ github.event.pull_request.body }}", workflow)
        self.assertNotIn(
            'BODY="${{ github.event.pull_request.body }}"',
            workflow,
        )


if __name__ == "__main__":
    unittest.main()
