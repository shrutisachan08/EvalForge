
from app.providers.factory import get_provider
from app.judge.judge_engine import JudgeEngine

from app.evaluators.reference_evaluator import ReferenceEvaluator
from app.evaluators.reference_free_evaluator import ReferenceFreeEvaluator
from app.evaluators.pairwise_evaluators import PairwiseEvaluator

from app.evaluators.multi_judge_orchestrator import MultiJudgeOrchestrator
from app.evaluators.score_aggregator import scoreAggregator

from app.evaluators.schemas import (
    ReferenceEvaluationRequest,
    ReferenceFreeEvaluationRequest,
    PairwiseEvaluationRequest
)


def main():

    evaluation_type = "multi_judge"

    # ----------------------------------
    # 1. Normal single-judge evaluation
    # ----------------------------------

    if evaluation_type in [
        "reference_based",
        "reference_free",
        "pairwise"
    ]:

        provider = get_provider("groq")
        judge_engine = JudgeEngine(provider=provider)

        if evaluation_type == "reference_based":

            evaluator = ReferenceEvaluator(
                judge_engine=judge_engine
            )

            request = ReferenceEvaluationRequest(
                question="What is the capital of France?",
                reference_answer="Paris is the capital of France.",
                generated_answer="The capital of France is Paris."
            )

        elif evaluation_type == "reference_free":

            evaluator = ReferenceFreeEvaluator(
                judge_engine=judge_engine
            )

            request = ReferenceFreeEvaluationRequest(
                question="Why is the sky blue?",
                generated_answer=(
                    "The sky appears blue because molecules in Earth's "
                    "atmosphere scatter shorter wavelengths of sunlight, "
                    "such as blue light, more strongly than longer wavelengths."
                )
            )

        elif evaluation_type == "pairwise":

            evaluator = PairwiseEvaluator(
                judge_engine=judge_engine
            )

            request = PairwiseEvaluationRequest(
                question="What is the capital of France?",
                answer_a="London is the capital of France.",
                answer_b="Paris is the capital of France."
            )

        result = evaluator.evaluate(request)

        print(f"\n{evaluation_type.upper()} EVALUATION RESULT:")
        print(result.model_dump_json(indent=2))

    # ----------------------------------
    # 2. Multi-judge evaluation
    # ----------------------------------

    elif evaluation_type == "multi_judge":

        request = ReferenceEvaluationRequest(
            question="What is the capital of France?",
            reference_answer="Paris is the capital of France.",
            generated_answer="The capital of France is Paris."
        )

        groq_evaluator = ReferenceEvaluator(
            judge_engine=JudgeEngine(
                provider=get_provider("groq")
            )
        )

        gemini_evaluator = ReferenceEvaluator(
            judge_engine=JudgeEngine(
                provider=get_provider("gemini")
            )
        )

        orchestrator = MultiJudgeOrchestrator(
            evaluators={
                "groq": groq_evaluator,
                "gemini": gemini_evaluator
            },
            evaluation_type="reference_based"
        )

        multi_result = orchestrator.evaluate(request)

        print("\nINDIVIDUAL JUDGE RESULTS:")
        print(multi_result.model_dump_json(indent=2))

        aggregator = scoreAggregator()

        aggregated_result = aggregator.aggregate(
            [
                record.model_dump(mode="json")
                for record in multi_result.judge_results
            ]
        )

        print("\nAGGREGATED SCORES:")
        print(aggregated_result)

    else:
        raise ValueError("Invalid Evaluation Type")


if __name__ == "__main__":
    main()
