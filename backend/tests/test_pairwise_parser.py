import pytest
from app.evaluators.parsers.pairwise_parser import(
    parse_pairwise_response
)
from app.evaluators.schemas import PairwiseEvaluationResult

def test_parse_valid_pairwise_response():
    raw_response="""
     {
        "winner": "A",
        "reasoning": "Answer A is more accurate.",
        "overall_score_a": 5.0,
        "overall_score_b": 2.0
    }
    """
    result = parse_pairwise_response(raw_response)
    assert isinstance(result, PairwiseEvaluationResult)
    assert result.winner == "A"
    assert result.overall_score_a == 5.0
    assert result.overall_score_b == 2.0

def test_parse_invalid_json():

    raw_response = "This is not valid JSON"

    with pytest.raises(ValueError, match="Invalid JSON"):
        parse_pairwise_response(raw_response)

def test_parse_invalid_schema():

    raw_response = """
    {
        "winner": "A",
        "reasoning": "Answer A is better."
    }
    """

    with pytest.raises(
        ValueError,
        match="does not match the pairwise evaluation schema"
    ):
        parse_pairwise_response(raw_response)


def test_parse_invalid_winner():

    raw_response = """
    {
        "winner": "C",
        "reasoning": "Answer C is better.",
        "overall_score_a": 4.0,
        "overall_score_b": 3.0
    }
    """

    with pytest.raises(
        ValueError,
        match="does not match the pairwise evaluation schema"
    ):
        parse_pairwise_response(raw_response)
