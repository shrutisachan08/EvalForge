import pytest

from app.experiments.reliability_analysis import ReliabilityAnalysis

def create_statistical_results():
    return {
        "correctness": {
            "sample_count": 3,
            "pearson_correlation": 0.95,
            "spearman_correlation": 0.90,
            "mae": 0.3,
            "rmse": 0.4,
        },
        "overall_score": {
            "sample_count": 3,
            "pearson_correlation": 0.92,
            "spearman_correlation": 0.90,
            "mae": 0.4,
            "rmse": 0.5,
        },
    }


def create_experiment_report():
    return {
        "judge_name": "groq",

        "experiments": {
            "consistency": {"total_runs": 3},
            "position_bias": [{"winner": "A"}],
            "verbosity_bias": [{"score_difference": 0.5}],
        },

        "reliability_metrics": {
            "consistency": {
                "judge_name": "groq",
                "total_runs": 3,
                "mean_score": 4.5,
                "standard_deviation": 0.2,
                "minimum_score": 4.3,
                "maximum_score": 4.7,
                "score_range": 0.4,
            },

            "position_bias": {
                "total_experiments": 2,
                "first_position_count": 1,
                "second_position_count": 0,
                "content_consistent_count": 1,
                "inconclusive_count": 0,
                "position_biased_count": 1,
                "position_bias_rate": 50.0,
            },

            "verbosity_bias": {
                "total_experiments": 2,
                "average_score_difference": 0.5,
                "favors_verbose_count": 1,
                "favors_concise_count": 0,
                "no_difference_count": 1,
            },
        },
    }


def test_generate_combined_report():
    analyzer = ReliabilityAnalysis()

    result = analyzer.generate_report(
        create_statistical_results(),
        create_experiment_report(),
    )

    assert result["judge_name"] == "groq"
    assert "human_agreement" in result
    assert "llm_consistency" in result
    assert "position_bias" in result
    assert "verbosity_bias" in result
    assert "experiment_details" in result


def test_human_agreement_is_preserved():
    analyzer = ReliabilityAnalysis()

    statistical_results = create_statistical_results()

    result = analyzer.generate_report(
        statistical_results,
        create_experiment_report(),
    )

    assert result["human_agreement"] == statistical_results
    assert result["human_agreement"]["correctness"]["mae"] == 0.3


def test_experiment_metrics_are_preserved():
    analyzer = ReliabilityAnalysis()

    experiment_report = create_experiment_report()

    result = analyzer.generate_report(
        create_statistical_results(),
        experiment_report,
    )

    assert (
        result["llm_consistency"]
        == experiment_report["reliability_metrics"]["consistency"]
    )

    assert (
        result["position_bias"]
        == experiment_report["reliability_metrics"]["position_bias"]
    )

    assert (
        result["verbosity_bias"]
        == experiment_report["reliability_metrics"]["verbosity_bias"]
    )


def test_empty_statistical_results_raise_error():
    analyzer = ReliabilityAnalysis()

    with pytest.raises(ValueError, match="Statistical results cannot be empty"):
        analyzer.generate_report(
            {},
            create_experiment_report(),
        )


def test_missing_judge_name_raises_error():
    analyzer = ReliabilityAnalysis()

    experiment_report = create_experiment_report()
    del experiment_report["judge_name"]

    with pytest.raises(ValueError, match="judge_name"):
        analyzer.generate_report(
            create_statistical_results(),
            experiment_report,
        )


def test_missing_reliability_metrics_raise_error():
    analyzer = ReliabilityAnalysis()

    experiment_report = create_experiment_report()
    del experiment_report["reliability_metrics"]

    with pytest.raises(ValueError, match="reliability_metrics"):
        analyzer.generate_report(
            create_statistical_results(),
            experiment_report,
        )


def test_missing_individual_metric_raises_error():
    analyzer = ReliabilityAnalysis()

    experiment_report = create_experiment_report()
    del experiment_report["reliability_metrics"]["position_bias"]

    with pytest.raises(ValueError, match="position_bias"):
        analyzer.generate_report(
            create_statistical_results(),
            experiment_report,
        )
