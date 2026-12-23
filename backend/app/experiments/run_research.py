
from pathlib import Path
from typing import Any

from app.evaluators.schemas import ReferenceEvaluationResult
from app.experiments.human_annotation_manager import HumanAnnotationManager
from app.experiments.llm_human_comparison import LLMHumanComparison
from app.experiments.statistical_metrics import StatisticalMetrics
from app.experiments.reliability_analysis import ReliabilityAnalysis
from app.experiments.research_report_generator import ResearchReportGenerator


class ResearchWorkflow:
    """
    Runs the complete LLM-human research analysis workflow.
    """

    def __init__(self):
        self.comparator = LLMHumanComparison()
        self.statistical_metrics = StatisticalMetrics()
        self.reliability_analysis = ReliabilityAnalysis()
        self.report_generator = ResearchReportGenerator()

    def run(
        self,
        annotation_manager: HumanAnnotationManager,
        llm_results: dict[str, ReferenceEvaluationResult],
        experiment_report: dict[str, Any],
        output_dir: str | Path = "reports",
    ) -> dict[str, Any]:

        if not llm_results:
            raise ValueError("At least one LLM result is required.")

        # Step 1: Match LLM results with human annotations.
        comparison_reports = []

        for sample_id, llm_result in llm_results.items():

            human_annotations = (
                annotation_manager.get_annotations_for_sample(sample_id)
            )

            # Skip samples without human annotations.
            if not human_annotations:
                continue

            comparison = self.comparator.compare(
                sample_id=sample_id,
                llm_result=llm_result,
                human_annotations=human_annotations,
            )

            comparison_reports.append(comparison)

        if not comparison_reports:
            raise ValueError(
                "No matching LLM results and human annotations were found."
            )

        # Step 2: Calculate statistical metrics.
        statistical_results = self.statistical_metrics.calculate(
            comparison_reports
        )

        # Step 3: Combine human agreement and reliability metrics.
        reliability_report = self.reliability_analysis.generate_report(
            statistical_results=statistical_results,
            experiment_report=experiment_report,
        )

        # Step 4: Generate the final research report.
        research_report = self.report_generator.generate_report(
            judge_name=experiment_report["judge_name"],
            annotation_dataset=annotation_manager.get_dataset(),
            comparison_reports=comparison_reports,
            statistical_results=statistical_results,
            reliability_report=reliability_report,
        )

        # Step 5: Export JSON and Markdown files.
        output_dir = Path(output_dir)

        json_path = self.report_generator.export_json(
            research_report,
            output_dir / "research_report.json",
        )

        markdown_path = self.report_generator.export_markdown(
            research_report,
            output_dir / "research_report.md",
        )

        return {
            "report": research_report,
            "comparison_count": len(comparison_reports),
            "json_path": str(json_path),
            "markdown_path": str(markdown_path),
        }
