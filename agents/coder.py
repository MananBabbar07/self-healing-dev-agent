"""
The Coder Agent.
Responsible for generating Python logic and patching it based on error tracebacks.
"""

from openai import OpenAI

class CoderAgent:
    def __init__(self):
        # Automatically picks up OPENAI_API_KEY from the environment
        self.client = OpenAI()

    def generate_code(self, prompt: str, error: str = None, previous_code: str = None) -> str:
        """
        Generates Python code or fixes existing code based on tracebacks.
        """
        system_prompt = (
            "You are a Senior Staff Python Engineer. Your job is to write clean, efficient, "
            "and bug-free Python code. You MUST return ONLY valid, raw Python code. "
            "Do NOT wrap your response in markdown backticks. Do NOT provide explanations. "
            "Just the raw code string."
        )
        
        # Mode 1: Initial Creation
        user_prompt = f"Write a Python script to solve the following task:\n{prompt}"
        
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
            model="gpt-4o-mini",  # Fast and extremely cost-effective for looping
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.2  # Low temperature for highly deterministic, logical code
        )
        
        return self._clean_output(response.choices[0].message.content)

    def _clean_output(self, raw_text: str) -> str:
        """Strips markdown backticks if the LLM hallucinates them."""
        cleaned = raw_text.strip()
        if cleaned.startswith("```python"):
            cleaned = cleaned[9:]
        if cleaned.startswith("```"):
            cleaned = cleaned[3:]
        if cleaned.endswith("```"):
            cleaned = cleaned[:-3]
        return cleaned.strip()