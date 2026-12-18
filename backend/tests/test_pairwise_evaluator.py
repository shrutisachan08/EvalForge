
import pytest
from pydantic import ValidationError

from app.evaluators.pairwise_evaluators import PairwiseEvaluator
from app.evaluators.schemas import PairwiseEvaluationRequest


class FakeJudgeEngine:

    def evaluate(self, prompt: str) -> str:
        return """
        {
            "winner": "A",
            "reasoning": "Answer A is factually correct.",
            "overall_score_a": 5.0,
            "overall_score_b": 1.0
        }
        """


class InvalidFakeJudgeEngine:

    def evaluate(self, prompt: str) -> str:
        return "Invalid JSON response"


def test_pairwise_evaluator():

    evaluator = PairwiseEvaluator(
        judge_engine=FakeJudgeEngine()
    )

    request = PairwiseEvaluationRequest(
        question="What is the capital of France?",
        answer_a="Paris is the capital of France.",
        answer_b="London is the capital of France."
    )

    result = evaluator.evaluate(request)

    assert result.winner == "A"
    assert result.overall_score_a == 5.0
    assert result.overall_score_b == 1.0


def test_pairwise_evaluator_rejects_empty_question():

    with pytest.raises(ValidationError):
        PairwiseEvaluationRequest(
            question="",
            answer_a="Paris is the capital of France.",
            answer_b="London is the capital of France."
        )


def test_pairwise_evaluator_rejects_invalid_llm_response():

    evaluator = PairwiseEvaluator(
        judge_engine=InvalidFakeJudgeEngine()
    )

    request = PairwiseEvaluationRequest(
        question="What is the capital of France?",
        answer_a="Paris is the capital of France.",
        answer_b="London is the capital of France."
    )

    with pytest.raises(ValueError, match="Invalid JSON"):
        evaluator.evaluate(request)
        
class AnswerBFakeJudgeEngine:
    def evaluate(self,prompt:str)->str:
        return """
           {
            "winner": "B",
            "reasoning": "Answer B is more accurate.",
            "overall_score_a": 2.0,
            "overall_score_b": 5.0
        }
        """
class TieFakeJudgeEngine:
    def evaluate(self,prompt:str)->str:
        return """
        {
            "winner": "TIE",
            "reasoning": "Both answers are equally good.",
            "overall_score_a": 4.0,
            "overall_score_b": 4.0
        }
      """
def test_pairwise_evaluator_selects_answer_b():
    evaluator=PairwiseEvaluator(
        judge_engine=AnswerBFakeJudgeEngine()
    )
    request = PairwiseEvaluationRequest(
        question="What is the capital of France?",
        answer_a="London is the capital of France.",
        answer_b="Paris is the capital of France."
    )

    result = evaluator.evaluate(request)

    assert result.winner == "B"
    assert result.overall_score_a == 2.0
    assert result.overall_score_b == 5.0


def test_pairwise_evaluator_accepts_tie():

    evaluator = PairwiseEvaluator(
        judge_engine=TieFakeJudgeEngine()
    )

    request = PairwiseEvaluationRequest(
        question="What is the capital of France?",
        answer_a="Paris is the capital of France.",
        answer_b="The capital of France is Paris."
    )

    result = evaluator.evaluate(request)

    assert result.winner == "TIE"
    assert result.overall_score_a == result.overall_score_b


def test_pairwise_evaluator_sends_question_and_answers():

    class PromptCheckingJudgeEngine:

        def evaluate(self, prompt: str) -> str:

            assert "What is 2 + 2?" in prompt
            assert "The answer is 4." in prompt
            assert "The answer is 5." in prompt

            return """
            {
                "winner": "A",
                "reasoning": "Answer A is correct.",
                "overall_score_a": 5.0,
                "overall_score_b": 1.0
            }
            """

    evaluator = PairwiseEvaluator(
        judge_engine=PromptCheckingJudgeEngine()
    )

    request = PairwiseEvaluationRequest(
        question="What is 2 + 2?",
        answer_a="The answer is 4.",
        answer_b="The answer is 5."
    )

    result = evaluator.evaluate(request)

    assert result.winner == "A"
