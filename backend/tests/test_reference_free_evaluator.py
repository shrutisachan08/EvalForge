import pytest
from pydantic import ValidationError
from app.evaluators.reference_free_evaluator import ReferenceFreeEvaluator
from app.evaluators.schemas import ReferenceFreeEvaluationRequest

class FakeJudgeEngine:
      def evaluate(self, prompt: str) -> str:
        assert "What is the capital of France?" in prompt
        assert "Paris is the capital of France." in prompt
        return """
        {
            "correctness": {
                "score": 5,
                "reasoning": "The answer is factually accurate."
            },
            "relevance": {
                "score": 5,
                "reasoning": "It directly answers the question."
            },
            "completeness": {
                "score": 5,
                "reasoning": "All important information is covered."
            },
            "clarity": {
                "score": 5,
                "reasoning": "The answer is easy to understand."
            },
            "overall_score": 5.0,
            "overall_reasoning": "The answer is excellent."
        }
        """
def test_reference_free_evaluator():

    fake_engine = FakeJudgeEngine()
    evaluator = ReferenceFreeEvaluator(judge_engine=fake_engine)

    request = ReferenceFreeEvaluationRequest(
        question="What is the capital of France?",
        generated_answer="Paris is the capital of France."
    )

    result = evaluator.evaluate(request)

    assert result.correctness.score == 5
    assert result.relevance.score == 5
    assert result.completeness.score == 5
    assert result.clarity.score == 5
    assert result.overall_score == 5.0


def test_reference_free_evaluator_rejects_empty_question():

    with pytest.raises(ValidationError):
        ReferenceFreeEvaluationRequest(
            question="",
            generated_answer="Paris is the capital of France."
        )


def test_reference_free_evaluator_rejects_invalid_llm_response():

    class InvalidFakeJudgeEngine:

        def evaluate(self, prompt: str) -> str:
            return "This is not valid JSON"

    evaluator = ReferenceFreeEvaluator(
        judge_engine=InvalidFakeJudgeEngine()
    )

    request = ReferenceFreeEvaluationRequest(
        question="What is the capital of France?",
        generated_answer="Paris is the capital of France."
    )

    with pytest.raises(ValueError, match="Invalid JSON"):
        evaluator.evaluate(request)
