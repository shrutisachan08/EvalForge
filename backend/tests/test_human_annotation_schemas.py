
import pytest
from pydantic import ValidationError

from app.experiments.schemas import (
    HumanCriterionScore,
    HumanAnnotationRequest,
    HumanAnnotationRecord,
    HumanAnnotationDataset,
)


def create_annotation():
    return HumanAnnotationRequest(
        sample_id="sample_001",
        annotator_id="annotator_01",

        correctness=HumanCriterionScore(
            score=5,
            reasoning="Factually correct."
        ),

        relevance=HumanCriterionScore(
            score=5,
            reasoning="Directly answers the question."
        ),

        completeness=HumanCriterionScore(
            score=5,
            reasoning="Contains all required information."
        ),

        clarity=HumanCriterionScore(
            score=5,
            reasoning="Easy to understand."
        ),

        overall_score=5.0,
        overall_reasoning="Excellent answer."
    )


def test_valid_human_annotation():
    annotation = create_annotation()

    assert annotation.sample_id == "sample_001"
    assert annotation.annotator_id == "annotator_01"
    assert annotation.overall_score == 5.0


def test_criterion_score_must_be_between_one_and_five():
    with pytest.raises(ValidationError):
        HumanCriterionScore(score=6)


def test_criterion_score_cannot_be_zero():
    with pytest.raises(ValidationError):
        HumanCriterionScore(score=0)


def test_overall_score_must_be_valid():
    with pytest.raises(ValidationError):
        HumanAnnotationRequest(
            sample_id="sample_001",
            annotator_id="annotator_01",
            correctness=HumanCriterionScore(score=5),
            relevance=HumanCriterionScore(score=5),
            completeness=HumanCriterionScore(score=5),
            clarity=HumanCriterionScore(score=5),
            overall_score=6.0,
        )


def test_annotation_record_creation():
    annotation = create_annotation()

    record = HumanAnnotationRecord(
        **annotation.model_dump()
    )

    assert record.sample_id == annotation.sample_id
    assert record.overall_score == annotation.overall_score


def test_human_annotation_dataset():
    annotation = create_annotation()

    record = HumanAnnotationRecord(
        **annotation.model_dump()
    )

    dataset = HumanAnnotationDataset(
        annotations=[record],
        total_annotations=1,
    )

    assert dataset.total_annotations == 1
    assert len(dataset.annotations) == 1
