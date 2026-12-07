import pytest

from app.evaluators.parsers.reference_parser import parse_reference_response
from app.evaluators.schemas import ReferenceEvaluationResult

VALID_RESPONSE = """
{
    "correctness": {
        "score": 5,
        "reasoning": "Factually correct."
    },
    "relevance": {
        "score": 5,
        "reasoning": "Directly answers the question."
    },
    "completeness": {
        "score": 4,
        "reasoning": "Covers the main information."
    },
    "clarity": {
        "score": 5,
        "reasoning": "Clearly written."
    },
    "overall_score": 4.75,
    "overall_reasoning": "The answer closely matches the reference."
}
"""

def test_parse_valid_reference_response():
    result = parse_reference_response(VALID_RESPONSE)

    assert isinstance(result, ReferenceEvaluationResult)
    assert result.correctness.score == 5
    assert result.completeness.score == 4
    assert result.overall_score == 4.75
    
def test_parser_rejects_invalid_json():
    with pytest.raises(ValueError, match="Invalid JSON"):
        parse_reference_response("This is not JSON")

def test_parser_rejects_invalid_schema():
    invalid_response = """
    {
        "correctness": {
            "score": 8,
            "reasoning": "Invalid score."
        }
    }
    """

    with pytest.raises(ValueError, match="does not match"):
        parse_reference_response(invalid_response)
