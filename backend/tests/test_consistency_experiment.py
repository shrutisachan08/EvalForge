import pytest
from app.experiments.consistency_experiment import ConsistencyExperiment
from app.experiments.schemas import ConsistencyExperimentRequest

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
    return ConsistencyExperimentRequest(
        question="What is the capital of France?",
        reference_answer="Paris is the capital of France.",
        generated_answer="Paris is the capital of France.",
        repetitions=3,
    )

def test_consistency_experiment_runs_multiple_times(request_data):

    evaluator = FakeEvaluator([5.0, 4.0, 5.0])

    experiment = ConsistencyExperiment(
        evaluator=evaluator,
        judge_name="groq",
    )

    result = experiment.run(request_data)

    assert evaluator.call_count == 3
    assert result.total_runs == 3

def test_consistency_experiment_calculates_mean(request_data):

    evaluator = FakeEvaluator([5.0, 4.0, 5.0])

    experiment = ConsistencyExperiment(evaluator, "groq")

    result = experiment.run(request_data)

    assert result.mean_score == pytest.approx(14 / 3)


def test_consistency_experiment_calculates_range(request_data):

    evaluator = FakeEvaluator([5.0, 4.0, 5.0])

    experiment = ConsistencyExperiment(evaluator, "groq")

    result = experiment.run(request_data)

    assert result.minimum_score == 4.0
    assert result.maximum_score == 5.0
    assert result.score_range == 1.0

def test_consistency_experiment_calculates_standard_deviation(request_data):

    evaluator = FakeEvaluator([5.0, 4.0, 5.0])

    experiment = ConsistencyExperiment(evaluator, "groq")

    result = experiment.run(request_data)

    assert result.standard_deviation == pytest.approx(
        (2 / 9) ** 0.5
    )

def test_consistency_experiment_uses_same_input(request_data):

    evaluator = FakeEvaluator([5.0, 4.0, 5.0])

    experiment = ConsistencyExperiment(evaluator, "groq")

    experiment.run(request_data)

    assert len(evaluator.received_requests) == 3

    for received_request in evaluator.received_requests:
        assert received_request.question == request_data.question
        assert received_request.reference_answer == request_data.reference_answer
        assert received_request.generated_answer == request_data.generated_answer
