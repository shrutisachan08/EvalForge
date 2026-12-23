import json

import pytest

from app.experiments.research_report_generator import ResearchReportGenerator
from app.experiments.schemas import HumanAnnotationDataset

def create_annotation_dataset():
    return HumanAnnotationDataset(
        annotations=[],
        total_annotations=0,
    )

def create_statistical_results():
    return {
        "correctness": {
            "sample_count": 2,
            "pearson_correlation": 0.95,
            "spearman_correlation": 1.0,
            "mae": 0.5,
            "rmse": 0.7,
        }
    }
def create_reliability_report():
    return {
        "judge_name": "groq",
        "human_agreement": create_statistical_results(),
        "llm_consistency": {
            "mean_score": 4.5,
            "standard_deviation": 0.2,
            "score_range": 0.4,
        },
        "position_bias": {
            "position_bias_rate": 0.25,
            "first_position_count": 1,
        },
        "verbosity_bias": {
            "average_score_difference": 0.3,
            "favors_verbose_count": 1,
        },
        "experiment_details": {},
    }
def create_comparison_reports():
    return [
        {
            "sample_id": "sample_1",
            "annotator_count": 2,
            "comparison": {},
        },
        {
            "sample_id": "sample_2",
            "annotator_count": 2,
            "comparison": {},
        },
    ]

def test_generate_report():
    generator = ResearchReportGenerator()

    report = generator.generate_report(
        judge_name="groq",
        annotation_dataset=create_annotation_dataset(),
        comparison_reports=create_comparison_reports(),
        statistical_results=create_statistical_results(),
        reliability_report=create_reliability_report(),
    )

    assert report["report_metadata"]["judge_name"] == "groq"
    assert report["report_metadata"]["total_compared_samples"] == 2
    assert "human_annotations" in report
    assert "llm_human_comparisons" in report
    assert "statistical_metrics" in report
    assert "reliability_analysis" in report


def test_generate_report_rejects_empty_comparisons():
    generator = ResearchReportGenerator()

    with pytest.raises(ValueError, match="At least one comparison report"):
        generator.generate_report(
            "groq",
            create_annotation_dataset(),
            [],
            create_statistical_results(),
            create_reliability_report(),
        )


def test_generate_report_rejects_mismatched_judge():
    generator = ResearchReportGenerator()

    with pytest.raises(ValueError, match="must match"):
        generator.generate_report(
            "gemini",
            create_annotation_dataset(),
            create_comparison_reports(),
            create_statistical_results(),
            create_reliability_report(),
        )


def test_export_json(tmp_path):
    generator = ResearchReportGenerator()

    report = generator.generate_report(
        "groq",
        create_annotation_dataset(),
        create_comparison_reports(),
        create_statistical_results(),
        create_reliability_report(),
    )

    file_path = tmp_path / "reports" / "research_report.json"

    exported_path = generator.export_json(report, file_path)

    assert exported_path.exists()

    with exported_path.open("r", encoding="utf-8") as file:
        loaded_report = json.load(file)

    assert loaded_report["report_metadata"]["judge_name"] == "groq"
    assert loaded_report["report_metadata"]["total_compared_samples"] == 2


def test_export_markdown(tmp_path):
    generator = ResearchReportGenerator()

    report = generator.generate_report(
        "groq",
        create_annotation_dataset(),
        create_comparison_reports(),
        create_statistical_results(),
        create_reliability_report(),
    )

    file_path = tmp_path / "reports" / "research_report.md"

    exported_path = generator.export_markdown(report, file_path)

    assert exported_path.exists()

    content = exported_path.read_text(encoding="utf-8")

    assert "# LLM-as-a-Judge Research Report" in content
    assert "LLM–Human Agreement" in content
    assert "Consistency" in content
    assert "Position Bias" in content
    assert "Verbosity Bias" in content
    assert "Limitations" in content


def test_format_none_correlation_as_na():
    assert ResearchReportGenerator._format_metric(None) == "N/A"


def test_format_numeric_metric():
    assert ResearchReportGenerator._format_metric(0.9567) == "0.957"
