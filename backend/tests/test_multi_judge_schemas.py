import pytest
from pydantic import ValidationError
from app.evaluators.schemas import(
    JudgeEvaluationRecord,
    MultiJudgeEvaluationResult
)

def test_successful_judge_record():
    record=JudgeEvaluationRecord(
        judge_name="groq",
        status="success",
        result={"overall_score":4.5}   
    )
    assert record.judge_name=="groq"
    assert record.status=="success"
    assert record.result["overall_score"]==4.5
    
def test_failed_judge_record():
    record=JudgeEvaluationRecord(
        judge_name="gemini",
        status="failed",
        error="Provider request failed"
    )
    assert record.status=="failed"
    assert record.error=="Provider request failed"
    assert record.result is None
    
def test_multi_judge_result():
    result=MultiJudgeEvaluationResult(
        evaluation_type="reference_based",
        judge_results=[
            JudgeEvaluationRecord(
                judge_name="groq",
                status="success",
                result={"overall_score":4.5}
            ),
            JudgeEvaluationRecord(
                judge_name="gemini",
                status="success",
                resuult={"overall_score":4.0}
            )
        ]
    )
    assert len(result.judge_results)==2
    assert result.evaluation_type=="reference_based"
    
def test_invalid_evaluation_type():
    with pytest.raises(ValidationError):
        MultiJudgeEvaluationResult(
            evaluation_type="invalid",
            judge_results=[]
        )