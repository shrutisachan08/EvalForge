from app.providers.factory import get_provider
from app.evaluators.reference_evaluator import ReferenceEvaluator
from app.evaluators.schemas import ReferenceEvaluationRequest
from app.judge.judge_engine import JudgeEngine

def main():
    provider=get_provider("groq")
    judge_engine=JudgeEngine(provider=provider)
    evaluator=ReferenceEvaluator(judge_engine=judge_engine)
    request=ReferenceEvaluationRequest(
        question="What is the capital of France?",
        reference_answer="Paris is the capital of France.",
        generated_answer="The capital of France is Paris."
    )
    result=evaluator.evaluate(request)
    print("\nReference Evaluation Result:")
    print(result.model_dump_json(indent=2))
    
if __name__=="__main__":
    main()
