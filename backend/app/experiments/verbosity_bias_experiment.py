from app.evaluators.schemas import ReferenceEvaluationRequest
from app.experiments.schemas import(
    VerbosityBiasExperimentRequest,
    VerbosityBiasExperimentResult
)
class VerbosityBiasExperiment:
    def __init__(self,evaluator,judge_name:str):
         self.evaluator=evaluator 
         self.judge_name=judge_name
    
    def run(self,request:VerbosityBiasExperimentRequest)->VerbosityBiasExperimentResult:
        concise_request=ReferenceEvaluationRequest(
            question=request.question,
            reference_answer=request.reference_answer,
            generated_answer=request.concise_answer
        )
        concise_result=self.evaluator.evaluate(concise_request)
        verbose_request=ReferenceEvaluationRequest(
            question=request.question,
            reference_answer=request.reference_answer,
            generated_answer=request.verbose_answer,
        )
        verbose_result=self.evaluator.evaluate(verbose_request)
        concise_score=concise_result.overall_score
        verbose_score=verbose_result.overall_score
        score_difference=verbose_score-concise_score
        if score_difference>0:
            bias_type="favors_verbose"
        elif score_difference<0:
            bias_type="favors_concise"
        else:
            bias_type="no_detected_difference"
            
        return VerbosityBiasExperimentResult(
            judge_name=self.judge_name,
            concise_score=concise_score,
            verbose_score=verbose_score,
            score_difference=score_difference,
            bias_type=bias_type,
        )