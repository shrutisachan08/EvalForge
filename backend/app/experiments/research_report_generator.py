import json
from datetime import datetime,timezone
from pathlib import Path
from typing import Any
from app.experiments.schemas import HumanAnnotationDataset
class ResearchReportGenerator:
    def generate_report(self,judge_name:str,annotation_dataset:HumanAnnotationDataset,comparison_reports:list[dict],statistical_results:dict,
                        reliability_report:dict)->dict[str,Any]:
        if not judge_name.strip():
            raise ValueError("Judge name cannot be empty.")
        
        if not comparison_reports:
            raise ValueError("At least one comparison report is required.")
        
        if not statistical_results:
            raise ValueError("Statistical results cannot be empty.")
        
        if not reliability_report:
            raise ValueError("Reliability report cannot be empty.")
        
        if reliability_report.get("judge_name") != judge_name:
            raise ValueError(
                "Judge name must match the reliability report."
            )

        return {
            "report_metadata": {
                "generated_at": datetime.now(timezone.utc).isoformat(),
                "judge_name": judge_name,
                "total_human_annotations": annotation_dataset.total_annotations,
                "total_compared_samples": len(comparison_reports),
            },
            "human_annotations": annotation_dataset.model_dump(mode="json"),
            "llm_human_comparisons": comparison_reports,
            "statistical_metrics": statistical_results,
            "reliability_analysis": reliability_report,
        }

    def export_json(
        self,
        report: dict[str, Any],
        file_path: str | Path,
    ) -> Path:

        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        with path.open("w", encoding="utf-8") as file:
            json.dump(report, file, indent=4, ensure_ascii=False)

        return path

    def export_markdown(
        self,
        report: dict[str, Any],
        file_path: str | Path,
    ) -> Path:

        metadata = report["report_metadata"]
        statistics = report["statistical_metrics"]
        reliability = report["reliability_analysis"]

        lines = [
            "# LLM-as-a-Judge Research Report",
            "",
            "## 1. Report Overview",
            "",
            f"- **Judge:** {metadata['judge_name']}",
            f"- **Generated at:** {metadata['generated_at']}",
            f"- **Human annotations:** {metadata['total_human_annotations']}",
            f"- **Compared samples:** {metadata['total_compared_samples']}",
            "",
            "## 2. LLM–Human Agreement",
            "",
            "| Criterion | Samples | Pearson | Spearman | MAE | RMSE |",
            "|---|---:|---:|---:|---:|---:|",
        ]

        for criterion, metrics in statistics.items():
            pearson = self._format_metric(
                metrics.get("pearson_correlation")
            )
            spearman = self._format_metric(
                metrics.get("spearman_correlation")
            )

            lines.append(
                f"| {criterion} "
                f"| {metrics['sample_count']} "
                f"| {pearson} "
                f"| {spearman} "
                f"| {metrics['mae']:.3f} "
                f"| {metrics['rmse']:.3f} |"
            )

        lines.extend([
            "",
            "## 3. LLM Reliability",
            "",
            "### 3.1 Consistency",
            "",
            f"- **Mean score:** {reliability['llm_consistency'].get('mean_score')}",
            f"- **Standard deviation:** {reliability['llm_consistency'].get('standard_deviation')}",
            f"- **Score range:** {reliability['llm_consistency'].get('score_range')}",
            "",
            "### 3.2 Position Bias",
            "",
        ])

        for key, value in reliability["position_bias"].items():
            lines.append(f"- **{key.replace('_', ' ').title()}:** {value}")

        lines.extend([
            "",
            "### 3.3 Verbosity Bias",
            "",
        ])

        for key, value in reliability["verbosity_bias"].items():
            lines.append(f"- **{key.replace('_', ' ').title()}:** {value}")

        lines.extend([
            "",
            "## 4. Research Interpretation",
            "",
            "- Pearson and Spearman describe association between LLM and human scores.",
            "- MAE and RMSE describe the magnitude of scoring errors.",
            "- Consistency metrics describe variation across repeated LLM evaluations.",
            "- Position and verbosity metrics describe potential evaluation biases.",
            "- Correlation alone does not establish agreement or reliability.",
            "",
            "## 5. Limitations",
            "",
            "- Results depend on the quality and size of the human-annotated dataset.",
            "- Human-average scores can hide disagreement between individual annotators.",
            "- Correlation estimates may be unstable with small sample sizes.",
            "- Bias experiments should use multiple representative examples.",
            "- These metrics do not establish that the judge is reliable for every task or domain.",
            "",
        ])

        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join(lines), encoding="utf-8")

        return path

    @staticmethod
    def _format_metric(value: float | None) -> str:
        if value is None:
            return "N/A"
        return f"{value:.3f}"
            