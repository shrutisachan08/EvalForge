import pytest

from app.evaluators.schemas import ReferenceFreeEvaluationResult
from app.evaluators.parsers.reference_free_parser import (
    parse_reference_free_response,
)


def test_parse_valid_reference_free_response():

    raw_response = """
    {
        "correctness": {
            "score": 5,
            "reasoning": "The answer is factually accurate."
        },
        "relevance": {
            "score": 5,
            "reasoning": "It directly answers the question."
        },
        "completeness": {
            "score": 5,
            "reasoning": "All important information is covered."
        },
        "clarity": {
            "score": 5,
            "reasoning": "The answer is easy to understand."
        },
        "overall_score": 5.0,
        "overall_reasoning": "The answer is excellent."
    }
    """

    result = parse_reference_free_response(raw_response)

    assert isinstance(result, ReferenceFreeEvaluationResult)
    assert result.correctness.score == 5
    assert result.overall_score == 5.0


def test_parse_invalid_json():

    raw_response = "This is not valid JSON"

    with pytest.raises(ValueError, match="Invalid JSON"):
        parse_reference_free_response(raw_response)


def test_parse_invalid_reference_free_schema():

    raw_response = """
    {
        "correctness": {
            "score": 8,
            "reasoning": "Incorrect score."
        }
    }
    """

    with pytest.raises(
        ValueError,
        match="does not match the reference-free evaluation schema"
    ):
        parse_reference_free_response(raw_response)
