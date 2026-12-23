
import json
from pathlib import Path

from app.experiments.schemas import (
    HumanAnnotationRequest,
    HumanAnnotationRecord,
    HumanAnnotationDataset,
)


class HumanAnnotationManager:
    """
    Manages human evaluation annotations.

    Supports:
    - Adding annotations
    - Preventing duplicate annotations
    - Retrieving annotations
    - Filtering annotations by sample
    - Exporting datasets to JSON
    - Loading datasets from JSON
    """

    def __init__(self):
        self._annotations: dict[
            tuple[str, str], HumanAnnotationRecord
        ] = {}

    def add_annotation(
        self,
        request: HumanAnnotationRequest,
    ) -> HumanAnnotationRecord:

        key = (request.sample_id, request.annotator_id)

        if key in self._annotations:
            raise ValueError(
                "This annotator has already evaluated this sample."
            )

        record = HumanAnnotationRecord(
            **request.model_dump()
        )

        self._annotations[key] = record

        return record

    def get_annotation(
        self,
        sample_id: str,
        annotator_id: str,
    ) -> HumanAnnotationRecord | None:

        key = (sample_id, annotator_id)

        return self._annotations.get(key)

    def get_annotations_for_sample(
        self,
        sample_id: str,
    ) -> list[HumanAnnotationRecord]:

        return [
            annotation
            for annotation in self._annotations.values()
            if annotation.sample_id == sample_id
        ]

    def get_dataset(self) -> HumanAnnotationDataset:

        annotations = list(self._annotations.values())

        return HumanAnnotationDataset(
            annotations=annotations,
            total_annotations=len(annotations),
        )
    def export_dataset(
        self,
        file_path: str | Path,
    ) -> Path:

        path = Path(file_path)

        path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        dataset = self.get_dataset()

        with path.open("w", encoding="utf-8") as file:
            file.write(
                dataset.model_dump_json(indent=4)
            )

        return path

    @classmethod
    def load_dataset(
        cls,
        file_path: str | Path,
    ) -> "HumanAnnotationManager":

        path = Path(file_path)

        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        dataset = HumanAnnotationDataset.model_validate(data)

        manager = cls()

        for annotation in dataset.annotations:

            key = (
                annotation.sample_id,
                annotation.annotator_id,
            )

            if key in manager._annotations:
                raise ValueError(
                    "Dataset contains duplicate sample and annotator pairs."
                )

            manager._annotations[key] = annotation

        return manager
