from pydantic import BaseModel,ConfigDict, Field
from typing import Any,Literal
class ReferenceEvaluationRequest(BaseModel):
    """
    Schema for reference evaluation request.
    """
    question:str=Field(...,min_length=1)
    reference_answer:str=Field(...,min_length=1)
    generated_answer:str=Field(...,min_length=1)
    
class CriterionScore(BaseModel):
    """
    Schema for criterion score.
    """
    score:int=Field(...,ge=0,le=5)
    reasoning:str=Field(...,min_length=1)

class ReferenceEvaluationResult(BaseModel):
    """
    Schema for reference evaluation result.
    """
    correctness:CriterionScore
    relevance:CriterionScore
    completeness:CriterionScore
    clarity:CriterionScore
    overall_score:float=Field(...,ge=1,le=5)
    overall_reasoning:str=Field(...,min_length=1)
    
class ReferenceFreeEvaluationRequest(BaseModel):
    """
    Schema for reference-free evaluation request.
    """
    question:str=Field(...,min_length=1)
    generated_answer:str=Field(...,min_length=1)
    
class ReferenceFreeEvaluationResult(BaseModel):
    """
    Schema for reference-free evaluation result.
    """
    correctness:CriterionScore
    relevance:CriterionScore
    completeness:CriterionScore
    clarity:CriterionScore
    overall_score:float=Field(...,ge=1,le=5)
    overall_reasoning:str=Field(...,min_length=1)
    
class PairwiseEvaluationRequest(BaseModel):
    """Input required for pairwise Evaluation"""
    question:str=Field(...,min_length=1)
    answer_a:str=Field(...,min_length=1)
    answer_b:str=Field(...,min_length=1)
    
class PairwiseEvaluationResult(BaseModel):
    """Structured result returned by the pairwise evaluator"""
    winner:Literal["A","B","TIE"]
    reasoning:str=Field(...,min_length=1)
    overall_score_a:float=Field(...,ge=1,le=5)
    overall_score_b:float=Field(...,ge=1,le=5)
    
class JudgeEvaluationRecord(BaseModel):
    """Stores the result from one individual judge"""
    judge_name:str=Field(...,min_length=1)
    status:Literal["success","failed"]
    result:dict[str, Any]|None=None
    error:str|None=None
    
class MultiJudgeEvaluationResult(BaseModel):
    "Stores the result from multiple judges."
    evaluation_type:Literal[
        "reference_based",
        "reference_free",
        "pairwise"
    ]
    judge_results: list[JudgeEvaluationRecord]
