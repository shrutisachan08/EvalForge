from app.experiments.consistency_experiment import ConsistencyExperiment
from app.experiments.position_bias_experiment import PositionBiasExperiment
from app.experiments.verbosity_bias_experiment import VerbosityBiasExperiment
from app.experiments.reliability_metrics import ReliabilityMetrics


class ExperimentRunner:
    """Runs all reliability experiments and generates a combined report."""

    def __init__(
        self,
        reference_evaluator,
        pairwise_evaluator,
        judge_name: str,
    ):
        self.reference_evaluator = reference_evaluator
        self.pairwise_evaluator = pairwise_evaluator
        self.judge_name = judge_name

    def run(
        self,
        consistency_request,
        position_requests: list,
        verbosity_requests: list,
    ) -> dict:

        # 1. Run consistency experiment.
        consistency_experiment = ConsistencyExperiment(
            evaluator=self.reference_evaluator,
            judge_name=self.judge_name,
        )

        consistency_result = consistency_experiment.run(
            consistency_request
        )

        # 2. Run position bias experiments.
        position_experiment = PositionBiasExperiment(
            evaluator=self.pairwise_evaluator,
            judge_name=self.judge_name,
        )

        position_results = [
            position_experiment.run(request)
            for request in position_requests
        ]

        # 3. Run verbosity bias experiments.
        verbosity_experiment = VerbosityBiasExperiment(
            evaluator=self.reference_evaluator,
            judge_name=self.judge_name,
        )

        verbosity_results = [
            verbosity_experiment.run(request)
            for request in verbosity_requests
        ]

        # 4. Calculate reliability metrics.
        consistency_metrics = (
            ReliabilityMetrics.calculate_consistency_metrics(
                consistency_result
            )
        )

        position_metrics = (
            ReliabilityMetrics.calculate_position_bias_metrics(
                position_results
            )
        )

        verbosity_metrics = (
            ReliabilityMetrics.calculate_verbosity_metrics(
                verbosity_results
            )
        )

        # 5. Return complete report.
        return {
            "judge_name": self.judge_name,
            "experiments": {
                "consistency": consistency_result.model_dump(mode="json"),
                "position_bias": [
                    result.model_dump(mode="json")
                    for result in position_results
                ],
                "verbosity_bias": [
                    result.model_dump(mode="json")
                    for result in verbosity_results
                ],
            },
            "reliability_metrics": {
                "consistency": consistency_metrics,
                "position_bias": position_metrics,
                "verbosity_bias": verbosity_metrics,
            },
        }