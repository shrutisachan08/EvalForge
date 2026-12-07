from app.judge.judge_engine import JudgeEngine
from app.evaluators.schemas import(
    ReferenceEvaluationResult,
    ReferenceEvaluationRequest,
)
from app.evaluators.prompts.reference_based import(
    build_reference_prompt,
)
from app.evaluators.parsers.reference_parser import (
    parse_reference_response,
)

class ReferenceEvaluator:
    def __init__(self,judge_engine:JudgeEngine|None=None):
        self.judge_engine=judge_engine or JudgeEngine()
    def evaluate(self,request:ReferenceEvaluationRequest)->ReferenceEvaluationResult:
        prompt=build_reference_prompt(
            question=request.question,
            reference_answer=request.reference_answer,
            generated_answer=request.generated_answer
        )
        raw_response=self.judge_engine.evaluate(prompt=prompt)
        result=parse_reference_response(raw_response)
        return result