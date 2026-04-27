import requests


class OllamaLLM:
    def __init__(self, model="llama3", base_url="http://127.0.0.1:11434"):
        self.model = model
        self.base_url = base_url

    def generate(self, prompt: str, temperature: float = 0.3) -> str:
        try:
            response = requests.post(
                f"{self.base_url}/api/generate",
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "options": {
                        "temperature": temperature,
                        "num_predict": 450
                    }
                },
                timeout=60
            )

            if response.status_code != 200:
                return f"LLM_ERROR: {response.text}"

            return response.json().get("response", "").strip()

        except Exception as e:
            return f"LLM_ERROR: {str(e)}"

    def available(self) -> bool:
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=3)
            return response.status_code == 200
        except Exception:
            return False
