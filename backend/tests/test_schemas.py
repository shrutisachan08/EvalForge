import pytest
from pydantic import ValidationError
from app.evaluators.schemas import(
    ReferenceEvaluationRequest,
    CriterionScore,
    ReferenceEvaluationResult,
    ReferenceFreeEvaluationRequest,
    ReferenceFreeEvaluationResult,
    PairwiseEvaluationRequest,
    PairwiseEvaluationResult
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
    
def test_valid_reference_free_request():
    request=ReferenceFreeEvaluationRequest(
        question="What is the capital of France?",
        generated_answer="Paris is the capital of France."
    )
    assert request.question=="What is the capital of France?"
    assert request.generated_answer=="Paris is the capital of France."
    
def test_reference_free_request_rejects_empty_question():
    with pytest.raises(ValidationError):
        ReferenceFreeEvaluationRequest(
            question="",
            generated_answer="Paris is the capital of France."
        )
    
def test_reference_free_request_rejects_empty_generated_answer():
    with pytest.raises(ValidationError):
        ReferenceFreeEvaluationRequest(
            question="What is the capital of France?",
            generated_answer=""
        )
        
def test_valid_reference_free_result():
    result = ReferenceFreeEvaluationResult(
        correctness=CriterionScore(score=5, reasoning="Factually correct."),
        relevance=CriterionScore(score=5, reasoning="Directly answers the question."),
        completeness=CriterionScore(score=5, reasoning="Contains all necessary information."),
        clarity=CriterionScore(score=5, reasoning="Easy to understand."),
        overall_score=5.0,
        overall_reasoning="The answer is excellent."
    )
    assert result.overall_score == 5.0
    assert result.correctness.score == 5
    
def test_valid_pairwise_request():
    request=PairwiseEvaluationRequest(
        question="What is the capital of France?",
        answer_a="Paris is the capital of France.",
        answer_b="The capital of France is London."
    )
    assert request.answer_a=="Paris is the capital of France."
    assert request.answer_b=="The capital of France is London."
    
def test_pairwise_request_rejects_empty_answer():
    with pytest.raises(ValidationError):
        PairwiseEvaluationRequest(
            question="What is the capital of France?",
            answer_a="",
            answer_b="London is the capital of France."
        )
        
def test_valid_pairwise_result():
    result = PairwiseEvaluationResult(
        winner="A",
        reasoning="Answer A is factually correct.",
        overall_score_a=5.0,
        overall_score_b=1.0
    )
    assert result.winner == "A"
    assert result.overall_score_a == 5.0
    
def test_pairwise_result_accepts_tie():
    result = PairwiseEvaluationResult(
        winner="TIE",
        reasoning="Both answers are equally good.",
        overall_score_a=4.0,
        overall_score_b=4.0
    )
    assert result.winner == "TIE"
    
def test_pairwise_result_rejects_invalid_winner():
    with pytest.raises(ValidationError):
        PairwiseEvaluationResult(
            winner="C",
            reasoning="Invalid winner.",
            overall_score_a=4.0,
            overall_score_b=3.0
        )