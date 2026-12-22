import statistics
from app.evaluators.schemas import ReferenceEvaluationRequest
from app.experiments.schemas import(
    ConsistencyExperimentRequest,
    ConsistencyExperimentResult,
    ConsistencyRunRecord
)
class ConsistencyExperiment:
    """Measures how consistently LLM judge evaluates the same input."""
    def __init__(self,evaluator,judge_name:str):
        self.evaluator=evaluator
        self.judge_name=judge_name
        
    def run(self,request:ConsistencyExperimentRequest)->ConsistencyExperimentResult:
        runs=[]
        for run_number in range(1,request.repetitions+1):
            evaluation_request=ReferenceEvaluationRequest(
                question=request.question,
                reference_answer=request.reference_answer,
                generated_answer=request.generated_answer,
            )
            result=self.evaluator.evaluate(evaluation_request)
            runs.append(
                ConsistencyRunRecord(
                    run_number=run_number,
                    overall_score=result.overall_score,
                )
            )
        scores=[run.overall_score for run in runs]
        return ConsistencyExperimentResult(
            judge_name=self.judge_name,
            total_runs=len(runs),
            runs=runs,
            mean_score=statistics.mean(scores),
            standard_deviation=statistics.pstdev(scores),
            minimum_score=min(scores),
            maximum_score=max(scores),
            score_range=max(scores)-min(scores)
        )