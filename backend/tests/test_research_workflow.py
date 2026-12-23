
from app.experiments.schemas import (
    HumanAnnotationRequest,
    HumanCriterionScore,
)
from app.experiments.human_annotation_manager import HumanAnnotationManager
from app.experiments.llm_human_comparison import LLMHumanComparison
from app.experiments.statistical_metrics import StatisticalMetrics
from app.experiments.reliability_analysis import ReliabilityAnalysis
from app.experiments.research_report_generator import ResearchReportGenerator

from app.evaluators.schemas import (
    ReferenceEvaluationResult,
    CriterionScore,
)


def create_human_annotation(sample_id, annotator_id, score):
    return HumanAnnotationRequest(
        sample_id=sample_id,
        annotator_id=annotator_id,
        correctness=HumanCriterionScore(score=score),
        relevance=HumanCriterionScore(score=score),
        completeness=HumanCriterionScore(score=score),
        clarity=HumanCriterionScore(score=score),
        overall_score=float(score),
    )


def create_llm_result(score):
    return ReferenceEvaluationResult(
        correctness=CriterionScore(
            score=score,
            reasoning="LLM correctness evaluation",
        ),
        relevance=CriterionScore(
            score=score,
            reasoning="LLM relevance evaluation",
        ),
        completeness=CriterionScore(
            score=score,
            reasoning="LLM completeness evaluation",
        ),
        clarity=CriterionScore(
            score=score,
            reasoning="LLM clarity evaluation",
        ),
        overall_score=float(score),
        overall_reasoning="LLM overall evaluation",
    )


def create_experiment_report():
    return {
        "judge_name": "groq",
        "experiments": {
            "consistency": {},
            "position_bias": [],
            "verbosity_bias": [],
        },
        "reliability_metrics": {
            "consistency": {
                "mean_score": 4.0,
                "standard_deviation": 0.2,
                "score_range": 0.5,
            },
            "position_bias": {
                "position_bias_rate": 0.25,
            },
            "verbosity_bias": {
                "average_score_difference": 0.2,
            },
        },
    }


def test_complete_research_workflow(tmp_path):

    # 1. Create human annotations.
    manager = HumanAnnotationManager()

    manager.add_annotation(
        create_human_annotation("sample_1", "human_1", 3)
    )
    manager.add_annotation(
        create_human_annotation("sample_1", "human_2", 3)
    )

    manager.add_annotation(
        create_human_annotation("sample_2", "human_1", 5)
    )
    manager.add_annotation(
        create_human_annotation("sample_2", "human_2", 5)
    )

    dataset = manager.get_dataset()

    assert dataset.total_annotations == 4

    # 2. Compare LLM scores with human scores.
    comparator = LLMHumanComparison()

    comparison_reports = []

    samples = [
        ("sample_1", create_llm_result(3)),
        ("sample_2", create_llm_result(5)),
    ]

    for sample_id, llm_result in samples:

        human_annotations = manager.get_annotations_for_sample(
            sample_id
        )

        comparison = comparator.compare(
            sample_id,
            llm_result,
            human_annotations,
        )

        comparison_reports.append(comparison)

    assert len(comparison_reports) == 2

    # 3. Calculate statistical metrics.
    calculator = StatisticalMetrics()

    statistical_results = calculator.calculate(
        comparison_reports
    )

    assert statistical_results["correctness"]["sample_count"] == 2
    assert statistical_results["correctness"]["mae"] == 0.0

    # 4. Generate combined reliability analysis.
    analyzer = ReliabilityAnalysis()

    reliability_report = analyzer.generate_report(
        statistical_results,
        create_experiment_report(),
    )

    assert reliability_report["judge_name"] == "groq"

    # 5. Generate the final research report.
    generator = ResearchReportGenerator()

    final_report = generator.generate_report(
        judge_name="groq",
        annotation_dataset=dataset,
        comparison_reports=comparison_reports,
        statistical_results=statistical_results,
        reliability_report=reliability_report,
    )

    assert final_report["report_metadata"]["total_human_annotations"] == 4
    assert final_report["report_metadata"]["total_compared_samples"] == 2

    # 6. Export JSON and Markdown reports.
    json_path = generator.export_json(
        final_report,
        tmp_path / "research_report.json",
    )

    markdown_path = generator.export_markdown(
        final_report,
        tmp_path / "research_report.md",
    )

    assert json_path.exists()
    assert markdown_path.exists()

    assert json_path.stat().st_size > 0
    assert markdown_path.stat().st_size > 0

    markdown_content = markdown_path.read_text(encoding="utf-8")

    assert "LLM-as-a-Judge Research Report" in markdown_content
    assert "LLM–Human Agreement" in markdown_content
