import pytest
from app.evaluators.score_aggregator import scoreAggregator
def test_score_aggregation():
    judge_results = [
        {
            "status": "success",
            "result": {
                "correctness": {"score": 5},
                "relevance": {"score": 4},
                "completeness": {"score": 5},
                "clarity": {"score": 4},
                "overall_score": 5.0,
            },
        },
        {
            "status": "success",
            "result": {
                "correctness": {"score": 3},
                "relevance": {"score": 4},
                "completeness": {"score": 4},
                "clarity": {"score": 2},
                "overall_score": 3.5,
            },
        },
    ]
    aggregator = scoreAggregator()
    result = aggregator.aggregate(judge_results)
    assert result["successful_judge_count"] == 2
    correctness = result["aggregated_scores"]["correctness"]
    assert correctness["mean"] == 4.0
    assert correctness["median"] == 4.0
    assert correctness["minimum"] == 3.0
    assert correctness["maximum"] == 5.0
    assert correctness["range"] == 2.0
def test_failed_judge_is_ignored():
    judge_results = [
        {
            "status": "success",
            "result": {
                "correctness": {"score": 5},
                "overall_score": 5.0,
            },
        },
        {
            "status": "failed",
            "result": None,
        },
    ]
    aggregator = scoreAggregator()
    result = aggregator.aggregate(judge_results)
    assert result["successful_judge_count"] == 1
    assert result["aggregated_scores"]["correctness"]["mean"] == 5.0
def test_no_successful_judges():
    judge_results = [
        {
            "status": "failed",
            "result": None,
        }
    ]

    aggregator = scoreAggregator()

    with pytest.raises(ValueError, match="No successful judge results"):
        aggregator.aggregate(judge_results)


def test_standard_deviation():
    judge_results = [
        {
            "status": "success",
            "result": {"correctness": {"score": 5}},
        },
        {
            "status": "success",
            "result": {"correctness": {"score": 3}},
        },
    ]

    aggregator = scoreAggregator()
    result = aggregator.aggregate(judge_results)

    std_dev = result["aggregated_scores"]["correctness"][
        "standard_deviation"
    ]

    assert std_dev == 1.0
