import statistics

from app.experiments.schemas import (
    ConsistencyExperimentResult,
    PositionBiasExperimentResult,
    VerbosityBiasExperimentResult,
)
class ReliabilityMetrics:
    """Calculates reliability and bias metrics from experiment results."""

    @staticmethod
    def calculate_consistency_metrics(
        result: ConsistencyExperimentResult,
    ) -> dict:
        scores = [run.overall_score for run in result.runs]

        return {
            "judge_name": result.judge_name,
            "total_runs": len(scores),
            "mean_score": statistics.mean(scores),
            "standard_deviation": statistics.pstdev(scores),
            "minimum_score": min(scores),
            "maximum_score": max(scores),
            "score_range": max(scores) - min(scores),
        }

    @staticmethod
    def calculate_position_bias_metrics(
        results: list[PositionBiasExperimentResult],
    ) -> dict:
        first_position_count = sum(
            result.bias_type == "first_position" for result in results
        )

        second_position_count = sum(
            result.bias_type == "second_position" for result in results
        )

        content_consistent_count = sum(
            result.bias_type == "content_consistent" for result in results
        )

        inconclusive_count = sum(
            result.bias_type == "inconclusive" for result in results
        )

        conclusive_count = (
            first_position_count
            + second_position_count
            + content_consistent_count
        )

        position_biased_count = (
            first_position_count + second_position_count
        )

        position_bias_rate = (
            position_biased_count / conclusive_count * 100
            if conclusive_count > 0
            else None
        )

        return {
            "total_experiments": len(results),
            "first_position_count": first_position_count,
            "second_position_count": second_position_count,
            "content_consistent_count": content_consistent_count,
            "inconclusive_count": inconclusive_count,
            "position_biased_count": position_biased_count,
            "position_bias_rate": position_bias_rate,
        }

    @staticmethod
    def calculate_verbosity_metrics(
        results: list[VerbosityBiasExperimentResult],
    ) -> dict:
        if not results:
            return {
                "total_experiments": 0,
                "average_score_difference": None,
                "favors_verbose_count": 0,
                "favors_concise_count": 0,
                "no_difference_count": 0,
            }

        differences = [result.score_difference for result in results]

        return {
            "total_experiments": len(results),
            "average_score_difference": statistics.mean(differences),
            "favors_verbose_count": sum(
                result.bias_type == "favors_verbose" for result in results
            ),
            "favors_concise_count": sum(
                result.bias_type == "favors_concise" for result in results
            ),
            "no_difference_count": sum(
                result.bias_type == "no_detected_difference"
                for result in results
            ),
        }