import json
from pydantic import ValidationError
from app.evaluators.schemas import PairwiseEvaluationResult

def parse_pairwise_response(
    raw_response:str
)->PairwiseEvaluationResult:
    try:
        response_data=json.loads(raw_response)
        result=PairwiseEvaluationResult.model_validate(
            response_data
        )
        return result
    except json.JSONDecodeError as exc:
        raise ValueError(
            f"Invalid JSON response:{exc}"
        ) from exc
        
    except ValidationError as exc:
        raise ValueError(
            "LLM response does not match the pairwise evaluation schema"
        ) from exc
        