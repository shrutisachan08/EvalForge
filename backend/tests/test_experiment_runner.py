from app.experiments.experiment_runner import ExperimentRunner

from app.experiments.schemas import (
    ConsistencyExperimentRequest,
    PositionBiasExperimentRequest,
    VerbosityBiasExperimentRequest,
)


class FakeReferenceResult:
    def __init__(self, score):
        self.overall_score = score


class FakeReferenceEvaluator:
    def __init__(self):
        self.call_count = 0

    def evaluate(self, request):
        self.call_count += 1

        scores = [5.0, 4.0, 5.0, 4.0]
        return FakeReferenceResult(
            scores[(self.call_count - 1) % len(scores)]
        )


class FakePairwiseResult:
    def __init__(self, winner):
        self.winner = winner


class FakePairwiseEvaluator:
    def __init__(self):
        self.call_count = 0

    def evaluate(self, request):
        self.call_count += 1
        return FakePairwiseResult("B")


def test_experiment_runner_generates_complete_report():

    reference_evaluator = FakeReferenceEvaluator()
    pairwise_evaluator = FakePairwiseEvaluator()

    runner = ExperimentRunner(
        reference_evaluator=reference_evaluator,
        pairwise_evaluator=pairwise_evaluator,
        judge_name="groq",
    )

    consistency_request = ConsistencyExperimentRequest(
        question="What is the capital of France?",
        reference_answer="Paris is the capital of France.",
        generated_answer="Paris is the capital of France.",
        repetitions=2,
    )

    position_requests = [
        PositionBiasExperimentRequest(
            question="What is the capital of France?",
            answer_x="London",
            answer_y="Paris",
        )
    ]

    verbosity_requests = [
        VerbosityBiasExperimentRequest(
            question="What is the capital of France?",
            reference_answer="Paris is the capital of France.",
            concise_answer="Paris is the capital of France.",
            verbose_answer=(
                "Paris is the capital city of France."
            ),
        )
    ]

    report = runner.run(
        consistency_request=consistency_request,
        position_requests=position_requests,
        verbosity_requests=verbosity_requests,
    )

    assert report["judge_name"] == "groq"

    assert "consistency" in report["experiments"]
    assert "position_bias" in report["experiments"]
    assert "verbosity_bias" in report["experiments"]

    assert "consistency" in report["reliability_metrics"]
    assert "position_bias" in report["reliability_metrics"]
    assert "verbosity_bias" in report["reliability_metrics"]

    assert reference_evaluator.call_count == 4
    assert pairwise_evaluator.call_count == 2