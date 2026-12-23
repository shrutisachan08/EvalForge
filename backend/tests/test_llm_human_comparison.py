import pytest

from app.experiments.llm_human_comparison import LLMHumanComparison
from app.evaluators.schemas import ReferenceEvaluationResult, CriterionScore
from app.experiments.schemas import (
    HumanAnnotationRecord,
    HumanCriterionScore,
)

def create_llm_result():
    return ReferenceEvaluationResult(
        correctness=CriterionScore(score=4, reasoning="Mostly correct"),
        relevance=CriterionScore(score=5, reasoning="Relevant"),
        completeness=CriterionScore(score=3, reasoning="Incomplete"),
        clarity=CriterionScore(score=4, reasoning="Clear"),
        overall_score=4.0,
        overall_reasoning="Good response",
    )


def create_human_annotation(annotator_id, correctness, overall):
    return HumanAnnotationRecord(
        sample_id="sample_1",
        annotator_id=annotator_id,
        correctness=HumanCriterionScore(score=correctness),
        relevance=HumanCriterionScore(score=4),
        completeness=HumanCriterionScore(score=4),
        clarity=HumanCriterionScore(score=5),
        overall_score=overall,
    )


def test_comparison_with_one_human():
    comparator = LLMHumanComparison()

    llm_result = create_llm_result()
    annotations = [
        create_human_annotation("human_1", 5, 5.0)
    ]

    result = comparator.compare("sample_1", llm_result, annotations)

    assert result["annotator_count"] == 1
    assert result["comparison"]["correctness"]["llm_score"] == 4
    assert result["comparison"]["correctness"]["human_average_score"] == 5
    assert result["comparison"]["correctness"]["score_difference"] == -1


def test_comparison_with_multiple_humans():
    comparator = LLMHumanComparison()

    llm_result = create_llm_result()
    annotations = [
        create_human_annotation("human_1", 5, 5.0),
        create_human_annotation("human_2", 3, 3.0),
    ]

    result = comparator.compare("sample_1", llm_result, annotations)

    assert result["annotator_count"] == 2
    assert result["comparison"]["correctness"]["human_average_score"] == 4
    assert result["comparison"]["correctness"]["score_difference"] == 0


def test_comparison_includes_all_criteria():
    comparator = LLMHumanComparison()

    result = comparator.compare(
        "sample_1",
        create_llm_result(),
        [create_human_annotation("human_1", 4, 4.0)],
    )

    comparison = result["comparison"]

    assert "correctness" in comparison
    assert "relevance" in comparison
    assert "completeness" in comparison
    assert "clarity" in comparison
    assert "overall_score" in comparison


def test_comparison_rejects_empty_annotations():
    comparator = LLMHumanComparison()

    with pytest.raises(ValueError, match="At least one human annotation"):
        comparator.compare("sample_1", create_llm_result(), [])


def test_comparison_rejects_wrong_sample_id():
    comparator = LLMHumanComparison()

    annotations = [
        create_human_annotation("human_1", 4, 4.0)
    ]

    with pytest.raises(ValueError, match="same sample"):
        comparator.compare("sample_2", create_llm_result(), annotations)
