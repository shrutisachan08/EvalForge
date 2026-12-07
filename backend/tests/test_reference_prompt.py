from app.evaluators.prompts.reference_based import REFERENCE_EVALUATION_PROMPT, build_reference_prompt

def test_reference_evaluation_prompt_contains_placeholders():
    assert "{question}" in REFERENCE_EVALUATION_PROMPT
    assert "{reference_answer}" in REFERENCE_EVALUATION_PROMPT
    assert "{generated_answer}" in REFERENCE_EVALUATION_PROMPT
    
def test_reference_prompt_contains_criteria():
    assert "CORRECTNESS" in REFERENCE_EVALUATION_PROMPT
    assert "RELEVANCE" in REFERENCE_EVALUATION_PROMPT
    assert "COMPLETENESS" in REFERENCE_EVALUATION_PROMPT
    assert "CLARITY" in REFERENCE_EVALUATION_PROMPT
    
def test_reference_prompt_requests_json():
    assert "Return only JSON" in REFERENCE_EVALUATION_PROMPT
    
def test_build_reference_prompt_inserts_inputs():
    prompt=build_reference_prompt(
        question="What is the capital of France?",
        reference_answer="Paris is the capital of France.",
        generated_answer="The capital of France is Paris."
     )
    assert "What is the capital of France?" in prompt
    assert "Paris is the capital of France." in prompt
    assert "The capital of France is Paris." in prompt
    
def test_build_reference_prompt_replaces_placeholders():
    prompt=build_reference_prompt(
        question="Sample question",
        reference_answer="Sample reference",
        generated_answer="Sample generated answer"
    )
    assert "{question}" not in prompt
    assert "{reference_answer}" not in prompt
    assert "{generated_answer}" not in prompt
    