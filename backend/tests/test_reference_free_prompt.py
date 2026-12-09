from app.evaluators.prompts.reference_free import (
    REFERENCE_FREE_EVALUATION_PROMPT,
    build_reference_free_prompt
)

def test_reference_free_prompt_contains_placeholders():
    assert "{question}" in REFERENCE_FREE_EVALUATION_PROMPT
    assert "{generated_answer}" in REFERENCE_FREE_EVALUATION_PROMPT


def test_reference_free_prompt_contains_all_criteria():
    assert "CORRECTNESS" in REFERENCE_FREE_EVALUATION_PROMPT
    assert "RELEVANCE" in REFERENCE_FREE_EVALUATION_PROMPT
    assert "COMPLETENESS" in REFERENCE_FREE_EVALUATION_PROMPT
    assert "CLARITY" in REFERENCE_FREE_EVALUATION_PROMPT


def test_reference_free_prompt_requires_json():
    assert "Return only valid JSON" in REFERENCE_FREE_EVALUATION_PROMPT


def test_build_reference_free_prompt():
    prompt = build_reference_free_prompt(
        question="What is the capital of France?",
        generated_answer="Paris is the capital of France."
    )

    assert "What is the capital of France?" in prompt
    assert "Paris is the capital of France." in prompt
    assert "{question}" not in prompt
    assert "{generated_answer}" not in prompt
