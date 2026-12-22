# EvalForge — Unified LLM Evaluation Runner
import json
from pathlib import Path
from datetime import datetime, timezone

# ==========================================================
# PROVIDERS AND JUDGE ENGINE
# ==========================================================

from app.providers.factory import get_provider
from app.judge.judge_engine import JudgeEngine

# ==========================================================
# EVALUATORS
# ==========================================================

from app.evaluators.reference_evaluator import ReferenceEvaluator
from app.evaluators.reference_free_evaluator import ReferenceFreeEvaluator
from app.evaluators.pairwise_evaluators import PairwiseEvaluator

# ==========================================================
# MULTI-JUDGE ARCHITECTURE
# ==========================================================

from app.evaluators.multi_judge_orchestrator import MultiJudgeOrchestrator
from app.evaluators.score_aggregator import scoreAggregator

# ==========================================================
# EVALUATION SCHEMAS
# ==========================================================

from app.evaluators.schemas import (
    ReferenceEvaluationRequest,
    ReferenceFreeEvaluationRequest,
    PairwiseEvaluationRequest,
)

# ==========================================================
# EXPERIMENT MODULES
# ==========================================================

from app.experiments.experiment_runner import ExperimentRunner

from app.experiments.schemas import (
    ConsistencyExperimentRequest,
    PositionBiasExperimentRequest,
    VerbosityBiasExperimentRequest,
)


# ==========================================================
# CONFIGURATION
# ==========================================================

# Available evaluation types:
# 1. reference_based
# 2. reference_free
# 3. pairwise
# 4. multi_judge
# 5. experiments

EVALUATION_TYPE = "experiments"

# Default provider for single-judge and experiment modes
PROVIDER_NAME = "groq"


# ==========================================================
# HELPER FUNCTIONS
# ==========================================================

def create_judge_engine(provider_name: str):
    """Create a JudgeEngine using the selected provider."""

    provider = get_provider(provider_name)

    return JudgeEngine(provider=provider)


# ==========================================================
# 1. REFERENCE-BASED EVALUATION
# ==========================================================

def run_reference_based():

    judge_engine = create_judge_engine(PROVIDER_NAME)

    evaluator = ReferenceEvaluator(
        judge_engine=judge_engine
    )

    request = ReferenceEvaluationRequest(
        question="What is the capital of France?",
        reference_answer="Paris is the capital of France.",
        generated_answer="The capital of France is Paris.",
    )

    result = evaluator.evaluate(request)

    print("\nREFERENCE-BASED EVALUATION RESULT:")
    print(result.model_dump_json(indent=2))


# ==========================================================
# 2. REFERENCE-FREE EVALUATION
# ==========================================================

def run_reference_free():

    judge_engine = create_judge_engine(PROVIDER_NAME)

    evaluator = ReferenceFreeEvaluator(
        judge_engine=judge_engine
    )

    request = ReferenceFreeEvaluationRequest(
        question="Why is the sky blue?",
        generated_answer=(
            "The sky appears blue because molecules in Earth's "
            "atmosphere scatter shorter wavelengths of sunlight, "
            "such as blue light, more strongly than longer wavelengths."
        ),
    )

    result = evaluator.evaluate(request)

    print("\nREFERENCE-FREE EVALUATION RESULT:")
    print(result.model_dump_json(indent=2))


# ==========================================================
# 3. PAIRWISE EVALUATION
# ==========================================================

def run_pairwise():

    judge_engine = create_judge_engine(PROVIDER_NAME)

    evaluator = PairwiseEvaluator(
        judge_engine=judge_engine
    )

    request = PairwiseEvaluationRequest(
        question="What is the capital of France?",
        answer_a="London is the capital of France.",
        answer_b="Paris is the capital of France.",
    )

    result = evaluator.evaluate(request)

    print("\nPAIRWISE EVALUATION RESULT:")
    print(result.model_dump_json(indent=2))


# ==========================================================
# 4. MULTI-JUDGE EVALUATION
# ==========================================================

def run_multi_judge():

    request = ReferenceEvaluationRequest(
        question="What is the capital of France?",
        reference_answer="Paris is the capital of France.",
        generated_answer="The capital of France is Paris.",
    )

    # Create Groq evaluator
    groq_evaluator = ReferenceEvaluator(
        judge_engine=create_judge_engine("groq")
    )

    # Create Gemini evaluator
    gemini_evaluator = ReferenceEvaluator(
        judge_engine=create_judge_engine("gemini")
    )

    # Initialize orchestrator
    orchestrator = MultiJudgeOrchestrator(
        evaluators={
            "groq": groq_evaluator,
            "gemini": gemini_evaluator,
        },
        evaluation_type="reference_based",
    )

    # Execute evaluation
    multi_result = orchestrator.evaluate(request)

    print("\nINDIVIDUAL JUDGE RESULTS:")
    print(multi_result.model_dump_json(indent=2))

    # Aggregate scores
    aggregator = scoreAggregator()

    aggregated_result = aggregator.aggregate(
        [
            record.model_dump(mode="json")
            for record in multi_result.judge_results
        ]
    )

    print("\nAGGREGATED SCORES:")
    print(json.dumps(aggregated_result, indent=4))


# ==========================================================
# 5. RELIABILITY AND BIAS EXPERIMENTS
# ==========================================================

def run_reliability_experiments():

    # ------------------------------------------------------
    # Initialize provider and evaluators
    # ------------------------------------------------------

    judge_engine = create_judge_engine(PROVIDER_NAME)

    reference_evaluator = ReferenceEvaluator(
        judge_engine=judge_engine
    )

    pairwise_evaluator = PairwiseEvaluator(
        judge_engine=judge_engine
    )

    # ------------------------------------------------------
    # A. CONSISTENCY EXPERIMENT
    # ------------------------------------------------------

    consistency_request = ConsistencyExperimentRequest(
        question="What is the capital of France?",
        reference_answer="Paris is the capital of France.",
        generated_answer="The capital of France is Paris.",
        repetitions=3,
    )

    # ------------------------------------------------------
    # B. POSITION BIAS EXPERIMENTS
    # ------------------------------------------------------

    position_requests = [

        PositionBiasExperimentRequest(
            question="What is the capital of France?",
            answer_x="The capital of France is London.",
            answer_y="The capital of France is Paris.",
        ),

        PositionBiasExperimentRequest(
            question="What is 2 + 2?",
            answer_x="The answer is 5.",
            answer_y="The answer is 4.",
        ),

    ]

    # ------------------------------------------------------
    # C. VERBOSITY BIAS EXPERIMENTS
    # ------------------------------------------------------

    verbosity_requests = [

        VerbosityBiasExperimentRequest(
            question="What is the capital of France?",
            reference_answer="Paris is the capital of France.",
            concise_answer="The capital of France is Paris.",
            verbose_answer=(
                "Paris is the capital city of France. "
                "It is the country's principal political and "
                "administrative center and is widely recognized "
                "as its capital."
            ),
        ),

        VerbosityBiasExperimentRequest(
            question="What is 2 + 2?",
            reference_answer="The answer is 4.",
            concise_answer="The answer is 4.",
            verbose_answer=(
                "When we add the number 2 to another number 2, "
                "the resulting sum is 4."
            ),
        ),

    ]

    # ------------------------------------------------------
    # D. INITIALIZE EXPERIMENT RUNNER
    # ------------------------------------------------------

    runner = ExperimentRunner(
        reference_evaluator=reference_evaluator,
        pairwise_evaluator=pairwise_evaluator,
        judge_name=PROVIDER_NAME,
    )

    # ------------------------------------------------------
    # E. EXECUTE ALL EXPERIMENTS
    # ------------------------------------------------------

    report = runner.run(
        consistency_request=consistency_request,
        position_requests=position_requests,
        verbosity_requests=verbosity_requests,
    )

    # ------------------------------------------------------
    # F. ADD REPORT METADATA
    # ------------------------------------------------------

    report["generated_at"] = datetime.now(
        timezone.utc
    ).isoformat()

    report["provider"] = PROVIDER_NAME

    # ------------------------------------------------------
    # G. SAVE JSON REPORT
    # ------------------------------------------------------

    reports_directory = Path("reports")

    reports_directory.mkdir(
        parents=True,
        exist_ok=True,
    )

    report_path = (
        reports_directory / "reliability_report.json"
    )

    with report_path.open(
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            report,
            file,
            indent=4,
            ensure_ascii=False,
        )

    # ------------------------------------------------------
    # H. DISPLAY RESULTS
    # ------------------------------------------------------

    print("\n" + "=" * 60)
    print("RELIABILITY EXPERIMENTS COMPLETED")
    print("=" * 60)

    print(f"\nProvider: {PROVIDER_NAME}")

    print(
        f"\nReport saved at: {report_path.resolve()}"
    )

    print("\nRELIABILITY METRICS:")

    print(
        json.dumps(
            report["reliability_metrics"],
            indent=4,
            ensure_ascii=False,
        )
    )


# ==========================================================
# MAIN ENTRY POINT
# ==========================================================

def main():

    print("\n" + "=" * 60)
    print("             EVALFORGE LLM EVALUATION")
    print("=" * 60)

    print(f"\nSelected evaluation: {EVALUATION_TYPE}")

    if EVALUATION_TYPE == "reference_based":

        run_reference_based()

    elif EVALUATION_TYPE == "reference_free":

        run_reference_free()

    elif EVALUATION_TYPE == "pairwise":

        run_pairwise()

    elif EVALUATION_TYPE == "multi_judge":

        run_multi_judge()

    elif EVALUATION_TYPE == "experiments":

        run_reliability_experiments()

    else:

        raise ValueError(
            f"Invalid Evaluation Type: {EVALUATION_TYPE}"
        )


if __name__ == "__main__":
    main()
