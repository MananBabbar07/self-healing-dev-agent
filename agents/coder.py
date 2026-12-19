"""
The Coder Agent.
Responsible for generating Python logic and patching it based on error tracebacks.
"""

import os
from openai import OpenAI


class CoderAgent:
    def __init__(self, model: str | None = None) -> None:
        # Automatically picks up OPENAI_API_KEY and optional MODEL from the environment
        self.client = OpenAI()
        self.model = model or os.getenv("MODEL", "gpt-4o-mini")

    def generate_code(
        self,
        prompt: str,
        error: str | None = None,
        previous_code: str | None = None,
    ) -> str:
        """
        Generates Python code or fixes existing code based on tracebacks.
        """
        if not prompt or not prompt.strip():
            raise ValueError("Task prompt cannot be empty.")

        system_prompt = (
            "You are a Senior Staff Python Engineer. Your job is to write clean, efficient, "
            "and bug-free Python code. You MUST return ONLY valid, raw Python code. "
            "Do NOT wrap your response in markdown backticks. Do NOT provide explanations. "
            "Just the raw code string."
        )

        # Mode 1: Initial Creation
        user_prompt = f"Write a Python script to solve the following task:\n{prompt.strip()}"

        # Mode 2: Self-Healing Loop
        if error and previous_code:
            user_prompt = (
                f"The following Python code failed during execution.\n\n"
                f"Original Code:\n{previous_code}\n\n"
                f"Terminal Traceback:\n{error}\n\n"
                f"Please analyze the traceback and provide the fully corrected Python script. "
                f"Output ONLY raw code."
            )

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.2,  # Low temperature for highly deterministic, logical code
        )

        content = response.choices[0].message.content
        if not content:
            raise RuntimeError("OpenAI returned an empty response for code generation.")

        return self._clean_output(content)

    def _clean_output(self, raw_text: str | None) -> str:
        """Strips markdown backticks if the LLM hallucinates them."""
        if not raw_text:
            return ""

        cleaned = raw_text.strip()
        if cleaned.startswith("```python"):
            cleaned = cleaned[len("```python"):]
        elif cleaned.startswith("```"):
            cleaned = cleaned[len("```"):]

        if cleaned.endswith("```"):
            cleaned = cleaned[:-len("```")]

        return cleaned.strip()