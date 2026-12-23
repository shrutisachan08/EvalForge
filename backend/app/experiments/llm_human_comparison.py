from statistics import mean
from typing import Any
from app.evaluators.schemas import ReferenceEvaluationResult
from app.experiments.schemas import HumanAnnotationRecord

class LLMHumanComparison:
    CRITERIA=[
        "correctness",
        "relevance",
        "completeness",
        "clarity"
    ]
    
    def compare(self,sample_id:str,llm_result:ReferenceEvaluationResult,human_annotations:list[HumanAnnotationRecord])->dict[str,Any]:
        if not human_annotations:
            raise ValueError("At least one human annotation is required.")
        for annotation in human_annotations:
            if annotation.sample_id!=sample_id:
                raise ValueError(
                    "All human annotations must belong to same sample."
                )
        comparison={}
        for criterion in self.CRITERIA:

            llm_score = getattr(llm_result, criterion).score

            human_scores = [
                getattr(annotation, criterion).score
                for annotation in human_annotations
            ]

            human_average = mean(human_scores)

            comparison[criterion] = {
                "llm_score": llm_score,
                "human_average_score": human_average,
                "score_difference": llm_score - human_average,
            }
        llm_overall = llm_result.overall_score

        human_overall_scores = [
            annotation.overall_score
            for annotation in human_annotations
        ]

        human_overall_average = mean(human_overall_scores)

        comparison["overall_score"] = {
            "llm_score": llm_overall,
            "human_average_score": human_overall_average,
            "score_difference": llm_overall - human_overall_average,
        }

        return {
            "sample_id": sample_id,
            "annotator_count": len(human_annotations),
            "comparison": comparison,
        }
