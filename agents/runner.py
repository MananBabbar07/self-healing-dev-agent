"""
Execution environment for the Self-Healing Dev Agent.
Runs code safely in a subprocess and captures terminal logs.
"""

import subprocess
import sys
import os

class CodeRunner:
    """Executes Python files and captures standard output and error tracebacks."""
    
    def run_test(self, test_file_path: str) -> tuple[bool, str]:
        """
        Runs a test suite using the current Python executable.
        
        Args:
            test_file_path (str): The relative path to the test file.
            
        Returns:
            tuple[bool, str]: A boolean indicating success, and the terminal output string.
        """
        if not os.path.exists(test_file_path):
            return False, f"Execution Error: The file {test_file_path} does not exist."

        try:
            # Run the file in an isolated process
            result = subprocess.run(
                [sys.executable, test_file_path],
                capture_output=True,
                text=True,
                timeout=15  # CRITICAL: Prevents infinite loops
            )
            
            # Return code 0 means the script ran successfully without crashing
            if result.returncode == 0:
                return True, result.stdout.strip()
            else:
                # If it fails, we combine stdout and stderr to give the AI maximum context
                error_log = f"{result.stdout}\n{result.stderr}".strip()
                return False, error_log
                
        except subprocess.TimeoutExpired:
            return False, "Execution Error: The code timed out after 15 seconds. Check for infinite loops."
        except Exception as e:
            return False, f"System Error: Failed to execute subprocess. Details: {str(e)}"