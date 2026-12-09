
import json
from pydantic import ValidationError

from app.evaluators.schemas import ReferenceFreeEvaluationResult


def parse_reference_free_response(
    raw_response: str
) -> ReferenceFreeEvaluationResult:
    """
    Parse the LLM's JSON response and validate it
    against the ReferenceFreeEvaluationResult schema.
    """
    try:
        response_data = json.loads(raw_response)
        result = ReferenceFreeEvaluationResult.model_validate(
            response_data
        )

        return result

    except json.JSONDecodeError as exc:
        raise ValueError(
            f"Invalid JSON response: {exc}"
        ) from exc

    except ValidationError as exc:
        raise ValueError(
            "LLM response does not match the reference-free evaluation schema."
        ) from exc
