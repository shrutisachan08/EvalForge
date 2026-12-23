
import pytest

from app.experiments.schemas import (
    HumanCriterionScore,
    HumanAnnotationRequest,
)

from app.experiments.human_annotation_manager import (
    HumanAnnotationManager,
)


def create_annotation(
    sample_id="sample_001",
    annotator_id="human_01",
    score=5,
):

    return HumanAnnotationRequest(
        sample_id=sample_id,
        annotator_id=annotator_id,

        correctness=HumanCriterionScore(score=score),
        relevance=HumanCriterionScore(score=score),
        completeness=HumanCriterionScore(score=score),
        clarity=HumanCriterionScore(score=score),

        overall_score=float(score),
    )


def test_add_annotation():

    manager = HumanAnnotationManager()

    annotation = manager.add_annotation(
        create_annotation()
    )

    assert annotation.sample_id == "sample_001"
    assert annotation.annotator_id == "human_01"
    assert annotation.overall_score == 5.0


def test_prevent_duplicate_annotation():

    manager = HumanAnnotationManager()

    manager.add_annotation(create_annotation())

    with pytest.raises(ValueError):
        manager.add_annotation(create_annotation())


def test_get_specific_annotation():

    manager = HumanAnnotationManager()

    manager.add_annotation(create_annotation())

    annotation = manager.get_annotation(
        sample_id="sample_001",
        annotator_id="human_01",
    )

    assert annotation is not None
    assert annotation.overall_score == 5.0


def test_get_nonexistent_annotation():

    manager = HumanAnnotationManager()

    annotation = manager.get_annotation(
        sample_id="unknown",
        annotator_id="human_01",
    )

    assert annotation is None


def test_get_annotations_for_sample():

    manager = HumanAnnotationManager()

    manager.add_annotation(
        create_annotation("sample_001", "human_01", 5)
    )

    manager.add_annotation(
        create_annotation("sample_001", "human_02", 4)
    )

    manager.add_annotation(
        create_annotation("sample_002", "human_01", 3)
    )

    annotations = manager.get_annotations_for_sample(
        "sample_001"
    )

    assert len(annotations) == 2


def test_get_complete_dataset():

    manager = HumanAnnotationManager()

    manager.add_annotation(create_annotation())

    dataset = manager.get_dataset()

    assert dataset.total_annotations == 1
    assert len(dataset.annotations) == 1


def test_export_and_load_dataset(tmp_path):

    manager = HumanAnnotationManager()

    manager.add_annotation(create_annotation())

    file_path = tmp_path / "human_annotations.json"

    manager.export_dataset(file_path)

    loaded_manager = HumanAnnotationManager.load_dataset(
        file_path
    )

    dataset = loaded_manager.get_dataset()

    assert dataset.total_annotations == 1
    assert dataset.annotations[0].sample_id == "sample_001"
    assert dataset.annotations[0].overall_score == 5.0
