import pytest

from app.experiments.statistical_metrics import StatisticalMetrics

def create_report(sample_id, llm, human):
    return {
        "sample_id": sample_id,
        "annotator_count": 2,
        "comparison": {
            "correctness": {
                "llm_score": llm,
                "human_average_score": human,
            },
            "relevance": {
                "llm_score": llm,
                "human_average_score": human,
            },
            "completeness": {
                "llm_score": llm,
                "human_average_score": human,
            },
            "clarity": {
                "llm_score": llm,
                "human_average_score": human,
            },
            "overall_score": {
                "llm_score": float(llm),
                "human_average_score": float(human),
            },
        },
    }


def test_calculate_metrics():
    calculator = StatisticalMetrics()

    reports = [
        create_report("sample_1", 2, 2),
        create_report("sample_2", 3, 3),
        create_report("sample_3", 4, 4),
        create_report("sample_4", 5, 5),
    ]

    result = calculator.calculate(reports)

    correctness = result["correctness"]

    assert correctness["sample_count"] == 4
    assert correctness["pearson_correlation"] == pytest.approx(1.0)
    assert correctness["spearman_correlation"] == pytest.approx(1.0)
    assert correctness["mae"] == pytest.approx(0.0)
    assert correctness["rmse"] == pytest.approx(0.0)

def test_calculate_nonzero_errors():
    calculator = StatisticalMetrics()

    reports = [
        create_report("sample_1", 3, 4),
        create_report("sample_2", 4, 5),
    ]

    result = calculator.calculate(reports)

    correctness = result["correctness"]

    assert correctness["mae"] == pytest.approx(1.0)
    assert correctness["rmse"] == pytest.approx(1.0)

def test_correlation_is_none_for_one_sample():
    calculator = StatisticalMetrics()

    reports = [
        create_report("sample_1", 4, 5)
    ]

    result = calculator.calculate(reports)

    correctness = result["correctness"]

    assert correctness["pearson_correlation"] is None
    assert correctness["spearman_correlation"] is None


def test_correlation_is_none_for_constant_scores():
    calculator = StatisticalMetrics()

    reports = [
        create_report("sample_1", 4, 3),
        create_report("sample_2", 4, 4),
        create_report("sample_3", 4, 5),
    ]

    result = calculator.calculate(reports)

    correctness = result["correctness"]

    assert correctness["pearson_correlation"] is None
    assert correctness["spearman_correlation"] is None


def test_all_criteria_are_calculated():
    calculator = StatisticalMetrics()

    reports = [
        create_report("sample_1", 3, 4),
        create_report("sample_2", 4, 5),
    ]

    result = calculator.calculate(reports)

    assert "correctness" in result
    assert "relevance" in result
    assert "completeness" in result
    assert "clarity" in result
    assert "overall_score" in result


def test_empty_reports_raise_error():
    calculator = StatisticalMetrics()

    with pytest.raises(ValueError, match="At least one comparison report"):
        calculator.calculate([])
