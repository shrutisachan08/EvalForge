from pydantic import BaseModel,ConfigDict, Field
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