import pytest

from app.experiments.reliability_metrics import ReliabilityMetrics
from app.experiments.schemas import (
    ConsistencyExperimentResult,
    ConsistencyRunRecord,
    PositionBiasExperimentResult,
    VerbosityBiasExperimentResult,
)


def test_calculates_consistency_metrics():
    result = ConsistencyExperimentResult(
        judge_name="groq",
        total_runs=3,
        runs=[
            ConsistencyRunRecord(run_number=1, overall_score=5.0),
            ConsistencyRunRecord(run_number=2, overall_score=4.0),
            ConsistencyRunRecord(run_number=3, overall_score=5.0),
        ],
        mean_score=14 / 3,
        standard_deviation=(2 / 9) ** 0.5,
        minimum_score=4.0,
        maximum_score=5.0,
        score_range=1.0,
    )

    metrics = ReliabilityMetrics.calculate_consistency_metrics(result)

    assert metrics["judge_name"] == "groq"
    assert metrics["total_runs"] == 3
    assert metrics["mean_score"] == pytest.approx(14 / 3)
    assert metrics["standard_deviation"] == pytest.approx((2 / 9) ** 0.5)
    assert metrics["minimum_score"] == 4.0
    assert metrics["maximum_score"] == 5.0
    assert metrics["score_range"] == 1.0


def test_calculates_position_bias_rate():
    results = [
        PositionBiasExperimentResult(
            judge_name="groq",
            winner_original_order="A",
            winner_swapped_order="A",
            selected_answer_original_order="X",
            selected_answer_swapped_order="Y",
            position_bias_detected=True,
            bias_type="first_position",
        ),
        PositionBiasExperimentResult(
            judge_name="groq",
            winner_original_order="B",
            winner_swapped_order="B",
            selected_answer_original_order="Y",
            selected_answer_swapped_order="X",
            position_bias_detected=True,
            bias_type="second_position",
        ),
        PositionBiasExperimentResult(
            judge_name="groq",
            winner_original_order="B",
            winner_swapped_order="A",
            selected_answer_original_order="Y",
            selected_answer_swapped_order="Y",
            position_bias_detected=False,
            bias_type="content_consistent",
        ),
    ]

    metrics = ReliabilityMetrics.calculate_position_bias_metrics(results)

    assert metrics["position_biased_count"] == 2
    assert metrics["content_consistent_count"] == 1
    assert metrics["position_bias_rate"] == pytest.approx(200 / 3)


def test_excludes_inconclusive_position_results():
    results = [
        PositionBiasExperimentResult(
            judge_name="groq",
            winner_original_order="TIE",
            winner_swapped_order="A",
            selected_answer_original_order="TIE",
            selected_answer_swapped_order="Y",
            position_bias_detected=False,
            bias_type="inconclusive",
        ),
    ]

    metrics = ReliabilityMetrics.calculate_position_bias_metrics(results)

    assert metrics["inconclusive_count"] == 1
    assert metrics["position_bias_rate"] is None


def test_calculates_average_verbosity_difference():
    results = [
        VerbosityBiasExperimentResult(
            judge_name="groq",
            concise_score=4.0,
            verbose_score=5.0,
            score_difference=1.0,
            bias_type="favors_verbose",
        ),
        VerbosityBiasExperimentResult(
            judge_name="groq",
            concise_score=5.0,
            verbose_score=4.0,
            score_difference=-1.0,
            bias_type="favors_concise",
        ),
        VerbosityBiasExperimentResult(
            judge_name="groq",
            concise_score=4.0,
            verbose_score=4.0,
            score_difference=0.0,
            bias_type="no_detected_difference",
        ),
    ]

    metrics = ReliabilityMetrics.calculate_verbosity_metrics(results)

    assert metrics["average_score_difference"] == pytest.approx(0.0)
    assert metrics["favors_verbose_count"] == 1
    assert metrics["favors_concise_count"] == 1
    assert metrics["no_difference_count"] == 1


def test_handles_empty_verbosity_results():
    metrics = ReliabilityMetrics.calculate_verbosity_metrics([])
    assert metrics["total_experiments"] == 0
    assert metrics["average_score_difference"] is None


def test_handles_empty_position_results():
    metrics = ReliabilityMetrics.calculate_position_bias_metrics([])
    assert metrics["total_experiments"] == 0
    assert metrics["position_bias_rate"] is None