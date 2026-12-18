from app.judge.judge_engine import JudgeEngine

from app.evaluators.schemas import(
    PairwiseEvaluationResult,
    PairwiseEvaluationRequest
)

from app.evaluators.prompts.pairwise import (
    build_pairwise_prompt
)
from app.evaluators.parsers.pairwise_parser import(
    parse_pairwise_response
)
class PairwiseEvaluator:
    def __init__(self,judge_engine:JudgeEngine|None=None):
        self.judge_engine=judge_engine or JudgeEngine()
        
    def evaluate(self,request:PairwiseEvaluationRequest)->PairwiseEvaluationResult:
        prompt=build_pairwise_prompt(
            question=request.question,
            answer_a=request.answer_a,
            answer_b=request.answer_b
        )
        raw_response=self.judge_engine.evaluate(
            prompt=prompt
        )
        result=parse_pairwise_response(raw_response)
        return result