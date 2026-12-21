import pytest
from app.evaluators.multi_judge_orchestrator import MultiJudgeOrchestrator
from app.evaluators.schemas import (
    ReferenceEvaluationRequest,
)
class FakeEvaluator:
    def __init__(self, score):
        self.score = score

    def evaluate(self, request):
        score = self.score

        class FakeResult:
            def model_dump(self, mode=None):
                return {
                    "overall_score": score
                }

        return FakeResult()
class FailingEvaluator:
    def evaluate(self, request):
        raise RuntimeError("Simulated provider failure")
@pytest.fixture
def request_data():
    return ReferenceEvaluationRequest(
        question="What is the capital of France?",
        reference_answer="Paris is the capital of France.",
        generated_answer="Paris is the capital of France."
    )
def test_multiple_judges_success(request_data):
    evaluators = {
        "groq": FakeEvaluator(5.0),
        "gemini": FakeEvaluator(4.0),
    }

    orchestrator = MultiJudgeOrchestrator(
        evaluators=evaluators,
        evaluation_type="reference_based"
    )

    result = orchestrator.evaluate(request_data)

    assert len(result.judge_results) == 2
    assert result.judge_results[0].judge_name == "groq"
    assert result.judge_results[0].status == "success"
    assert result.judge_results[1].judge_name == "gemini"
    assert result.judge_results[1].status == "success"

def test_one_judge_failure_does_not_stop_others(request_data):
    evaluators = {
        "groq": FakeEvaluator(5.0),
        "gemini": FailingEvaluator(),
    }

    orchestrator = MultiJudgeOrchestrator(
        evaluators=evaluators,
        evaluation_type="reference_based"
    )

    result = orchestrator.evaluate(request_data)

    assert len(result.judge_results) == 2

    assert result.judge_results[0].status == "success"

    assert result.judge_results[1].status == "failed"
    assert "Simulated provider failure" in result.judge_results[1].error


def test_orchestrator_rejects_empty_evaluators():
    with pytest.raises(
        ValueError,
        match="At least one evaluator"
    ):
        MultiJudgeOrchestrator(
            evaluators={},
            evaluation_type="reference_based"
        )


def test_orchestrator_returns_correct_evaluation_type(request_data):
    orchestrator = MultiJudgeOrchestrator(
        evaluators={
            "groq": FakeEvaluator(5.0)
        },
        evaluation_type="reference_based"
    )

    result = orchestrator.evaluate(request_data)

    assert result.evaluation_type == "reference_based"
