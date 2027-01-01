
import pytest

from app.services.ai_service import AIService


def test_ai_service_initialization():

    service = AIService("local-llm")

    assert service.model_name == "local-llm"


def test_generate_response_success():

    service = AIService("local-llm")

    result = service.generate_response("Explain Kubernetes")

    assert result["model"] == "local-llm"
    assert result["response"] == "Processing: Explain Kubernetes"


def test_generate_response_empty_prompt():

    service = AIService("local-llm")

    with pytest.raises(ValueError):
        service.generate_response("")


def test_generate_response_whitespace_prompt():

    service = AIService("local-llm")

    with pytest.raises(ValueError):
        service.generate_response("   ")
