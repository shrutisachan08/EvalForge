import json
from pydantic import ValidationError
from app.evaluators.schemas import ReferenceEvaluationResult

def parse_reference_response(raw_response:str)->ReferenceEvaluationResult:
    """
    Parses the raw response from the reference evaluation and returns a ReferenceEvaluationResult.
    If the response is not valid JSON, it raises a ValueError.
    """
    try:
        response_data=json.loads(raw_response)
        result=ReferenceEvaluationResult.model_validate(response_data)
        return result
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON response: {e}") from e
    except ValidationError as e:
        raise ValueError(f"Response does not match expected schema: {e}") from e