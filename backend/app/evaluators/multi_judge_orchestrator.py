from typing import Any,Literal
from pydantic import BaseModel
from app.evaluators.schemas import (
    JudgeEvaluationRecord,
    MultiJudgeEvaluationResult
)
class MultiJudgeOrchestrator:
    def __init__(self,evaluators:dict[str,Any],evaluation_type:Literal[
        "reference_based",
        "reference_free",
        "pairwise"
    ],):
        if not evaluators:
            raise ValueError("At least one evaluator needs to be provided.")
        self.evaluators=evaluators
        self.evaluation_type=evaluation_type
    def evaluate(self,request:BaseModel)->MultiJudgeEvaluationResult:
        judge_results=[]
        for judge_name,evaluator in self.evaluators.items():
            try:
                result=evaluator.evaluate(request)
                judge_results.append(
                    JudgeEvaluationRecord(
                        judge_name=judge_name,
                        status="success",
                        result=result.model_dump(mode="json"),
                    )
                )
            except Exception as exc:
                judge_results.append(
                    JudgeEvaluationRecord(
                        judge_name=judge_name,
                        status="failed",
                        error=str(exc)
                    )
                )
        return MultiJudgeEvaluationResult(
        evaluation_type=self.evaluation_type,
        judge_results=judge_results,
    )