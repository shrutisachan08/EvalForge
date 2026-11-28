import pytest

from app.judge.judge_engine import JudgeEngine
from app.providers.base import LLMProvider


class FakeProvider(LLMProvider):

    def generate_response(
        self,
        prompt,
        system_prompt=None,
        temperature=0.0,
        max_tokens=1024
    ):
        return "Fake evaluation response"


def test_judge_engine_uses_provider():

    fake_provider = FakeProvider()

    engine = JudgeEngine(
        provider=fake_provider
    )

    response = engine.evaluate(
        prompt="Evaluate this answer"
    )

    assert response == "Fake evaluation response"


def test_judge_engine_rejects_empty_prompt():

    engine = JudgeEngine(
        provider=FakeProvider()
    )

    with pytest.raises(ValueError, match="Prompt cannot be empty."):
        engine.evaluate(prompt="   ")