"""
The Tester Agent.
Responsible for generating rigorous unit tests for the provided Python solution.
"""

import os
from openai import OpenAI


class TesterAgent:
    def __init__(self, model: str | None = None) -> None:
        self.client = OpenAI()
        self.model = model or os.getenv("MODEL", "gpt-4o-mini")

    def generate_tests(self, solution_code: str) -> str:
        """
        Generates a robust unittest suite for the provided solution code.
        """
        if not solution_code or not solution_code.strip():
            raise ValueError("Solution code cannot be empty.")

        system_prompt = (
            "You are an expert QA Automation Engineer. Your job is to write a comprehensive "
            "Python `unittest` suite for the provided code. Cover edge cases, standard cases, "
            "and potential type errors. "
            "You MUST return ONLY valid, raw Python code. Do NOT wrap your response in markdown. "
            "Just the raw code string."
        )

        user_prompt = (
            f"Here is the code you need to test. Assume it is saved in a file named `solution.py`.\n\n"
            f"Write the tests using the built-in `unittest` framework. "
            f"Include `from solution import *` at the top of your test file.\n\n"
            f"Code to test:\n{solution_code}"
        )

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.2,
        )

        content = response.choices[0].message.content
        if not content:
            raise RuntimeError("OpenAI returned an empty response for test generation.")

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