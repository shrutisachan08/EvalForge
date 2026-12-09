from app.judge.judge_engine import JudgeEngine
from app.evaluators.schemas import(
    ReferenceFreeEvaluationResult,
    ReferenceFreeEvaluationRequest
)
from app.evaluators.prompts.reference_free import(
    build_reference_free_prompt
)
from app.evaluators.parsers.reference_free_parser import(
    parse_reference_free_response
)
class ReferenceFreeEvaluator:
    def __init__(self,judge_engine:JudgeEngine|None=None):
        self.judge_engine=judge_engine or JudgeEngine()
        
    def evaluate(self,request:ReferenceFreeEvaluationRequest)->ReferenceFreeEvaluationResult:
        prompt=build_reference_free_prompt(
            question=request.question,
            generated_answer=request.generated_answer
        )
        raw_response=self.judge_engine.evaluate(prompt=prompt)
        result=parse_reference_free_response(raw_response)
        return result