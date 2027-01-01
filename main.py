from app.services.ai_service import AIService


def main():

    ai_service = AIService("local-llm")

    prompt = "Explain Kubernetes"

    response = ai_service.generate_response(prompt)

    print(response)


if __name__ == "__main__":
    main()