from app.providers.factory import get_provider
from app.evaluators.reference_evaluator import ReferenceEvaluator
from app.evaluators.reference_free_evaluator import ReferenceFreeEvaluator
from app.evaluators.schemas import (ReferenceEvaluationRequest,
ReferenceFreeEvaluationRequest)
from app.judge.judge_engine import JudgeEngine

def main():
    provider=get_provider("groq")
    judge_engine=JudgeEngine(provider=provider)
    evaluation_type="reference_free"
    if evaluation_type=="reference_based":
        evaluator=ReferenceEvaluator(judge_engine=judge_engine)
        request=ReferenceEvaluationRequest(
            question="What is the capital of France?",
            reference_answer="Paris is the capital of France.",
            generated_answer="The capital of France is Paris."
        )
    elif evaluation_type=="reference_free":
        evaluator=ReferenceFreeEvaluator(judge_engine=judge_engine)
        request=ReferenceFreeEvaluationRequest(
             question="Why is the sky blue?",
            generated_answer=(
                "The sky appears blue because molecules in Earth's "
                "atmosphere scatter shorter wavelengths of sunlight, "
                "such as blue light, more strongly than longer wavelengths."
            )
        )
    else:
        raise ValueError("Invalid Evaluation Type")
    result=evaluator.evaluate(request)
    print(f"\n{evaluation_type.upper()} EVALUATION RESULT:")
    print(result.model_dump_json(indent=2))
    
if __name__=="__main__":
    main()
