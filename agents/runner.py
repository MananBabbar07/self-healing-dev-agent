"""
Execution environment for the Self-Healing Dev Agent.
Runs code safely in a subprocess and captures terminal logs.
"""

import os
import subprocess
import sys


class CodeRunner:
    """Executes Python files and captures standard output and error tracebacks."""

    def __init__(self, timeout: int | None = None) -> None:
        self.timeout = timeout if timeout is not None else int(os.getenv("TIMEOUT_SECONDS", "15"))

    def run_test(self, test_file_path: str) -> tuple[bool, str]:
        """
        Runs a test suite using the current Python executable.

        Args:
            test_file_path (str): The relative path to the test file.

        Returns:
            tuple[bool, str]: A boolean indicating success, and the terminal output string.
        """
        if not os.path.isfile(test_file_path):
            return False, f"Execution Error: The file {test_file_path} does not exist."

        try:
            # Run the file in an isolated process
            result = subprocess.run(
                [sys.executable, test_file_path],
                capture_output=True,
                text=True,
                timeout=self.timeout,  # CRITICAL: Prevents infinite loops
            )

            combined_output = "\n".join(
                part.strip() for part in (result.stdout, result.stderr) if part.strip()
            )

            # Return code 0 means the script ran successfully without crashing
            if result.returncode == 0:
                return True, combined_output or "Tests passed with no output."
            return False, combined_output

        except subprocess.TimeoutExpired:
            return (
                False,
                f"Execution Error: The code timed out after {self.timeout} seconds. Check for infinite loops.",
            )
        except Exception as exc:
            return False, f"System Error: Failed to execute subprocess. Details: {exc}"