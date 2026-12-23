from pydantic import BaseModel,Field
from typing import Literal
class ConsistencyExperimentRequest(BaseModel):
    """Input required to run a consistency experiment"""
    question:str=Field(...,min_length=1)
    reference_answer:str=Field(...,min_length=1)
    generated_answer:str=Field(...,min_length=1)
    repetitions:int=Field(default=5,ge=2,le=20)
    
class ConsistencyRunRecord(BaseModel):
    """stores one individual evaluation run."""
    run_number:int=Field(...,ge=1)
    overall_score:float=Field(...,ge=1,le=5)
    
class ConsistencyExperimentResult(BaseModel):
    """Stores all runs and consistency records."""
    judge_name:str=Field(...,min_length=1)
    total_runs:int=Field(...,ge=2)
    runs:list[ConsistencyRunRecord]
    mean_score:float=Field(...,ge=1,le=5)
    standard_deviation:float=Field(...,ge=0)
    minimum_score:float=Field(...,ge=1,le=5)
    maximum_score:float=Field(...,ge=1,le=5)
    score_range:float=Field(...,ge=0)
    
class PositionBiasExperimentRequest(BaseModel):
    question:str=Field(...,min_length=1)
    answer_x:str=Field(...,min_length=1)
    answer_y:str=Field(...,min_length=1)
    
class PositionBiasExperimentResult(BaseModel):
    judge_name:str=Field(...,min_length=1)
    winner_original_order:Literal["A","B","TIE"]
    winner_swapped_order:Literal["A","B","TIE"]
    
    selected_answer_original_order:Literal["X","Y","TIE"]
    selected_answer_swapped_order:Literal["X","Y","TIE"]
    
    position_bias_detected:bool
    bias_type:Literal[
        "first_position",
        "second_position",
        "content_consistent",
        "inconclusive",
    ]
    
class VerbosityBiasExperimentRequest(BaseModel):
    question:str=Field(...,min_length=1)
    reference_answer:str=Field(...,min_length=1)
    concise_answer:str=Field(...,min_length=1)
    verbose_answer:str=Field(...,min_length=1)
    
class VerbosityBiasExperimentResult(BaseModel):
    judge_name:str=Field(...,min_length=1)
    concise_score:float=Field(...,ge=1,le=5)
    verbose_score:float=Field(...,ge=1,le=5)
    score_difference:float
    bias_type:Literal[
        "favors_verbose",
        "favors_concise",
        "no_detected_difference",
    ]
    
class HumanCriterionScore(BaseModel):
    score:int=Field(...,ge=1,le=5)
    reasoning:str|None=None
    
class HumanAnnotationRequest(BaseModel):
    sample_id:str=Field(...,min_length=1)
    annotator_id:str=Field(...,min_length=1)
    correctness:HumanCriterionScore
    relevance:HumanCriterionScore
    completeness:HumanCriterionScore
    clarity:HumanCriterionScore
    overall_score:float=Field(...,ge=1,le=5)
    overall_reasoning:str|None=None
    
class HumanAnnotationRecord(BaseModel):
    sample_id:str
    annotator_id:str
    correctness:HumanCriterionScore
    relevance:HumanCriterionScore
    completeness:HumanCriterionScore
    clarity:HumanCriterionScore
    overall_score:float=Field(...,ge=1,le=5)
    overall_reasoning:str|None=None
    
class HumanAnnotationDataset(BaseModel):
    annotations:list[HumanAnnotationRecord]
    total_annotations:int=Field(...,ge=0)
    