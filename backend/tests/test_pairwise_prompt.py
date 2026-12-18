from app.evaluators.prompts.pairwise import(
    PAIRWISE_EVALUATION_PROMPT,
    build_pairwise_prompt
)

def test_pairwise_prompt_contains_placeholder():
   assert "{question}" in PAIRWISE_EVALUATION_PROMPT
   assert "{answer_a}" in PAIRWISE_EVALUATION_PROMPT
   assert "{answer_b}" in PAIRWISE_EVALUATION_PROMPT
   
def test_pairwise_prompt_contains_criteria():
    assert "CORRECTNESS" in PAIRWISE_EVALUATION_PROMPT
    assert "RELEVANCE" in PAIRWISE_EVALUATION_PROMPT
    assert "COMPLETENESS" in PAIRWISE_EVALUATION_PROMPT
    assert "CLARITY" in PAIRWISE_EVALUATION_PROMPT
    
def test_pairwise_prompt_contains_Winner_options():
    assert "A, B, TIE" in PAIRWISE_EVALUATION_PROMPT

def test_pairwise_prompt_requires_json():
    assert "valid JSON" in PAIRWISE_EVALUATION_PROMPT
    assert "Do not include markdown code fences" in PAIRWISE_EVALUATION_PROMPT
    
def test_build_pairwise_prompt():
    prompt=build_pairwise_prompt(
        question="What is the capital of France?",
        answer_a="Paris is the capital of France.",
        answer_b="London is the capital of France."
    )
    assert "What is the capital of France?" in prompt
    assert "Paris is the capital of France." in prompt
    assert "London is the capital of France." in prompt
    
def test_build_pairwise_prompt_removes_placeholders():
    prompt=build_pairwise_prompt(
        question="What is 2+2?",
        answer_a="4",
        answer_b="5"
    )
    assert "{question}" not in prompt
    assert "{answer_a}" not in prompt
    assert "{answer_b}" not in prompt 

 