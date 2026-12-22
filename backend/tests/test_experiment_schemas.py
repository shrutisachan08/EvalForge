import pytest
from pydantic import ValidationError
from app.experiments.schemas import(
    ConsistencyExperimentRequest,
    ConsistencyRunRecord,
 ConsistencyExperimentResult
)

def test_valid_consistency_request():
    request=ConsistencyExperimentRequest(
        question="What is the capital of France?",
        reference_answer="Paris is the capital of France.",
        generated_answer="Paris is the capital of France.",
        repetitions=5
    )
    assert request.repetitions==5
    
def test_rejects_invalid_repetitions():
    with pytest.raises(ValidationError):
        ConsistencyExperimentRequest(
            question="What is the capital of France?",
            reference_answer="Paris",
            generated_answer="Paris",
            repetitions=1
        )
        
def test_valid_consistency_run():
    run=ConsistencyRunRecord(
        run_number=1,
        overall_score=5.0
    )
    assert run.overall_score == 5.0
    
def test_valid_consistency_result():
    result=ConsistencyExperimentResult(
        judge_name="groq",
        total_runs=2,
        runs=[
            ConsistencyRunRecord(
                run_number=1,
                overall_score=5.0
            ),
            ConsistencyRunRecord(
                run_number=2.0,
                overall_score=4.0
            )
        ],
        mean_score=4.5,
        standard_deviation=0.5,
        minimum_score=4.0,
        maximum_score=5.0,
        score_range=1.0
    )
    assert result.total_runs==2
    assert result.score_range==1.0