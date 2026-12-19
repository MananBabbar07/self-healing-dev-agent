"""
Main orchestrator for the Self-Healing Dev Workflow Agent.
Handles code generation, automated testing, and recursive debugging.
"""

import os
from dotenv import load_dotenv

# Import our custom agents
from agents.coder import CoderAgent
from agents.tester import TesterAgent
from agents.runner import CodeRunner

# Initialize environment variables
load_dotenv()


def setup_sandbox() -> None:
    """Creates an isolated workspace for the AI to write and test code."""
    os.makedirs("workspace", exist_ok=True)
    with open("workspace/__init__.py", "w", encoding="utf-8") as f:
        f.write("")


def execute_autodebug_workflow(user_task: str, max_retries: int | None = None) -> None:
    """
    Executes the code -> test -> debug loop autonomously.
    """
    if not os.getenv("OPENAI_API_KEY"):
        raise ValueError("Critical environment variable OPENAI_API_KEY is missing. Check your .env file.")

    if max_retries is None:
        max_retries = int(os.getenv("MAX_RETRIES", "3"))

    print(f"\n{'='*50}\n🚀 INITIALIZING SELF-HEALING WORKFLOW\n{'='*50}")

    # Initialize the team
    coder = CoderAgent()
    tester = TesterAgent()
    runner = CodeRunner()

    setup_sandbox()

    # Phase 1: Initial Code & Test Generation
    print("\n🛠️  Step 1: Architecting solution...")
    try:
        current_code = coder.generate_code(user_task)
    except Exception as exc:
        print(f"❌ Failed to generate initial solution: {exc}")
        return

    with open("workspace/solution.py", "w", encoding="utf-8") as f:
        f.write(current_code)

    print("🧪 Step 2: Generating robust unit tests...")
    try:
        test_code = tester.generate_tests(current_code)
    except Exception as exc:
        print(f"❌ Failed to generate unit tests: {exc}")
        return

    with open("workspace/test_suite.py", "w", encoding="utf-8") as f:
        f.write(test_code)

    # Phase 2: The Execution & Self-Healing Loop
    print("\n" + "-"*30)
    for attempt in range(1, max_retries + 1):
        print(f"🏃 Execution Attempt {attempt}/{max_retries}...")

        # Run the tests in the sandbox safely using our subprocess runner
        passed, terminal_output = runner.run_test("workspace/test_suite.py")

        if passed:
            print("✅ SUCCESS! All tests passed.")
            print("Terminal Output:\n", terminal_output)
            print("-" * 30)
            break

        print("⚠️ TESTS FAILED. Initiating self-healing protocol...")
        if attempt == max_retries:
            print("❌ Maximum retries reached. Manual intervention required.")
            print("Final Traceback:\n", terminal_output)
            break

        # Feed the error back to the Coder agent to patch the file
        print("🔧 Coder agent is analyzing traceback and patching solution...")
        try:
            current_code = coder.generate_code(
                prompt=user_task,
                error=terminal_output,
                previous_code=current_code,
            )
        except Exception as exc:
            print(f"❌ Failed to patch solution on attempt {attempt}: {exc}")
            break

        # Overwrite the broken solution with the new fix
        with open("workspace/solution.py", "w", encoding="utf-8") as f:
            f.write(current_code)

    print(f"\n{'='*50}\n🎉 WORKFLOW COMPLETE. Check the 'workspace' folder.\n{'='*50}")


if __name__ == "__main__":
    print(f"\n{'='*50}\n🤖 AI DEV WORKFLOW ASSISTANT\n{'='*50}")
    try:
        task_input = input("👉 Describe the Python function you want me to build: ").strip()
    except (KeyboardInterrupt, EOFError):
        print("\n⚠️ Input cancelled. Terminating process.")
        raise SystemExit(0)

    if task_input:
        execute_autodebug_workflow(task_input)
    else:
        print("⚠️ No input provided. Terminating process.")