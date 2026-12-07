import pytest
from pydantic import ValidationError
from app.evaluators.reference_evaluator import ReferenceEvaluator
from app.evaluators.schemas import ReferenceEvaluationRequest

class FakeJudgeEngine:

    def evaluate(self, prompt: str) -> str:
        assert "What is the capital of France?" in prompt
        assert "Paris is the capital of France." in prompt

        return """
        {
            "correctness": {
                "score": 5,
                "reasoning": "Factually correct."
            },
            "relevance": {
                "score": 5,
                "reasoning": "Directly answers the question."
            },
            "completeness": {
                "score": 4,
                "reasoning": "Covers the main information."
            },
            "clarity": {
                "score": 5,
                "reasoning": "Clearly written."
            },
            "overall_score": 4.75,
            "overall_reasoning": "The answer closely matches the reference."
        }
        """
        
def test_reference_evaluator():
    evaluator = ReferenceEvaluator(
        judge_engine=FakeJudgeEngine()
    )

    request = ReferenceEvaluationRequest(
        question="What is the capital of France?",
        reference_answer="Paris is the capital of France.",
        generated_answer="The capital of France is Paris."
    )

    result = evaluator.evaluate(request)

    assert result.correctness.score == 5
    assert result.relevance.score == 5
    assert result.completeness.score == 4
    assert result.clarity.score == 5
    assert result.overall_score == 4.75
    
def test_reference_evaluator_rejects_empty_question():
    with pytest.raises(ValidationError):
        ReferenceEvaluationRequest(
            question="",
            reference_answer="Paris",
            generated_answer="Paris"
        )
        
def test_reference_evaluator_rejects_invalid_llm_response():
    class InvalidFakeJudgeEngine:

        def evaluate(self, prompt: str) -> str:
            return "This is not valid JSON"

    evaluator = ReferenceEvaluator(
        judge_engine=InvalidFakeJudgeEngine()
    )

    request = ReferenceEvaluationRequest(
        question="What is the capital of France?",
        reference_answer="Paris",
        generated_answer="Paris"
    )

    with pytest.raises(ValueError, match="Invalid JSON"):
        evaluator.evaluate(request)

