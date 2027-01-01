
class AIService:

    def __init__(self, model_name: str):
        self.model_name = model_name

    def generate_response(self, prompt: str) -> dict:

        if not prompt or not prompt.strip():
            raise ValueError("Prompt cannot be empty")

        return {
            "model": self.model_name,
            "response": f"Processing: {prompt}"
        }
