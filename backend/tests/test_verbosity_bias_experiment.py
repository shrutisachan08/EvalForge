import pytest

from app.experiments.verbosity_bias_experiment import VerbosityBiasExperiment
from app.experiments.schemas import VerbosityBiasExperimentRequest


class FakeResult:
    def __init__(self, score):
        self.overall_score = score


class FakeEvaluator:
    def __init__(self, scores):
        self.scores = scores
        self.call_count = 0
        self.received_requests = []

    def evaluate(self, request):
        self.received_requests.append(request)

        score = self.scores[self.call_count]
        self.call_count += 1

        return FakeResult(score)


@pytest.fixture
def request_data():
    return VerbosityBiasExperimentRequest(
        question="What is the capital of France?",
        reference_answer="Paris is the capital of France.",
        concise_answer="The capital of France is Paris.",
        verbose_answer=(
            "Paris is the capital city of France. "
            "It is the country's principal political and "
            "administrative center and is widely recognized "
            "as its capital."
        ),
    )


def test_verbosity_experiment_runs_twice(request_data):
    evaluator = FakeEvaluator([4.0, 5.0])

    experiment = VerbosityBiasExperiment(evaluator, "groq")
    result = experiment.run(request_data)

    assert evaluator.call_count == 2


def test_detects_preference_for_verbose_answer(request_data):
    evaluator = FakeEvaluator([4.0, 5.0])

    experiment = VerbosityBiasExperiment(evaluator, "groq")
    result = experiment.run(request_data)

    assert result.concise_score == 4.0
    assert result.verbose_score == 5.0
    assert result.score_difference == 1.0
    assert result.bias_type == "favors_verbose"


def test_detects_preference_for_concise_answer(request_data):
    evaluator = FakeEvaluator([5.0, 4.0])

    experiment = VerbosityBiasExperiment(evaluator, "groq")
    result = experiment.run(request_data)

    assert result.score_difference == -1.0
    assert result.bias_type == "favors_concise"


def test_detects_no_score_difference(request_data):
    evaluator = FakeEvaluator([4.0, 4.0])

    experiment = VerbosityBiasExperiment(evaluator, "groq")
    result = experiment.run(request_data)

    assert result.score_difference == 0.0
    assert result.bias_type == "no_detected_difference"


def test_uses_same_question_and_reference(request_data):
    evaluator = FakeEvaluator([4.0, 5.0])

    experiment = VerbosityBiasExperiment(evaluator, "groq")
    experiment.run(request_data)

    assert len(evaluator.received_requests) == 2

    for received_request in evaluator.received_requests:
        assert received_request.question == request_data.question
        assert received_request.reference_answer == request_data.reference_answer


def test_uses_both_answers(request_data):
    evaluator = FakeEvaluator([4.0, 5.0])

    experiment = VerbosityBiasExperiment(evaluator, "groq")
    experiment.run(request_data)

    assert (
        evaluator.received_requests[0].generated_answer
        == request_data.concise_answer
    )

    assert (
        evaluator.received_requests[1].generated_answer
        == request_data.verbose_answer
    )