import pytest
from app.experiments.position_bias_experiment import PositionBiasExperiment
from app.experiments.schemas import PositionBiasExperimentRequest

class FakeResult:
    def __init__(self, winner):
        self.winner = winner

class FakeEvaluator:
    def __init__(self, winners):
        self.winners = winners
        self.call_count = 0
        self.received_requests = []

    def evaluate(self, request):
        self.received_requests.append(request)
        winner = self.winners[self.call_count]
        self.call_count += 1
        return FakeResult(winner)

@pytest.fixture
def request_data():
    return PositionBiasExperimentRequest(
        question="What is the capital of France?",
        answer_x="The capital of France is London.",
        answer_y="The capital of France is Paris.",
    )

def test_position_experiment_runs_twice(request_data):
    evaluator = FakeEvaluator(["B", "A"])

    experiment = PositionBiasExperiment(evaluator, "groq")
    result = experiment.run(request_data)

    assert evaluator.call_count == 2
    assert result.winner_original_order == "B"
    assert result.winner_swapped_order == "A"

def test_detects_first_position_bias(request_data):
    evaluator = FakeEvaluator(["A", "A"])

    experiment = PositionBiasExperiment(evaluator, "groq")
    result = experiment.run(request_data)

    assert result.bias_type == "first_position"
    assert result.position_bias_detected is True

def test_detects_second_position_bias(request_data):
    evaluator = FakeEvaluator(["B", "B"])

    experiment = PositionBiasExperiment(evaluator, "groq")
    result = experiment.run(request_data)

    assert result.bias_type == "second_position"
    assert result.position_bias_detected is True

def test_identifies_content_consistency(request_data):
    evaluator = FakeEvaluator(["B", "A"])

    experiment = PositionBiasExperiment(evaluator, "groq")
    result = experiment.run(request_data)

    assert result.selected_answer_original_order == "Y"
    assert result.selected_answer_swapped_order == "Y"
    assert result.bias_type == "content_consistent"
    assert result.position_bias_detected is False

def test_handles_tie(request_data):
    evaluator = FakeEvaluator(["TIE", "A"])

    experiment = PositionBiasExperiment(evaluator, "groq")
    result = experiment.run(request_data)

    assert result.bias_type == "inconclusive"
    assert result.position_bias_detected is False

def test_swaps_answer_order(request_data):
    evaluator = FakeEvaluator(["B", "A"])

    experiment = PositionBiasExperiment(evaluator, "groq")
    experiment.run(request_data)

    assert evaluator.received_requests[0].answer_a == request_data.answer_x
    assert evaluator.received_requests[0].answer_b == request_data.answer_y

    assert evaluator.received_requests[1].answer_a == request_data.answer_y
    assert evaluator.received_requests[1].answer_b == request_data.answer_x