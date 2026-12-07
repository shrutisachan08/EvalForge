import pytest
from pydantic import ValidationError
from app.evaluators.schemas import(
    ReferenceEvaluationRequest,
    CriterionScore,
    ReferenceEvaluationResult
)

def test_valid_reference_evaluation_request():
    request=ReferenceEvaluationRequest(
        question="What is the capital of France?",
        reference_answer="The capital of France is Paris.",
        generated_answer="Paris is the capital of France."
    )
    assert request.question=="What is the capital of France?"

def test_empty_question_is_rejected():
    with pytest.raises(ValidationError):
        ReferenceEvaluationRequest(
            question="",
            reference_answer="Paris",
            generated_answer="Paris"
        )
def test_criterion_score_rejects_invalid_score():
    with pytest.raises(ValidationError):
        CriterionScore(
            score=6,
            reasoning="The answer is correct."
        )
        
def test_valid_reference_evaluation_result():
    result=ReferenceEvaluationResult(
        correctness={
            "score":5,
            "reasoning":"Factually correct."
        },
        relevance={
            "score":5,
            "reasoning":"Relevant to the question."
        },
         completeness={
             "score":4,
             "reasoning":"Covers the main information."
         },
         clarity={
             "score":5,
             "reasoning":"Clearly written."
         },
         overall_score=4.75,
         overall_reasoning="The generated answer closely matches the reference." 
    )
    assert result.overall_score==4.75