from backend.core.llm import OllamaLLM


class VerifierAgent:
    def __init__(self):
        self.llm = OllamaLLM()

    def verify(self, goal: str, output: str):
        prompt = f"""
You are a strict AI verifier.

Goal:
{goal}

Agent output:
{output}

Evaluate the output.

Return a concise review with:
1. Quality score out of 100
2. Missing items
3. Hallucination risk
4. Whether retry is needed

Format:
Score:
Missing:
Hallucination Risk:
Retry Needed:
Reason:
"""
        review = self.llm.generate(prompt, temperature=0.1)

        retry_needed = "retry needed: yes" in review.lower()

        return {
            "review": review,
            "retry_needed": retry_needed
        }
