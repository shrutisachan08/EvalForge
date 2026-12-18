PAIRWISE_EVALUATION_PROMPT="""You are an expert evaluator responsible for comparing two AI-generated
answers to the same question.

Your task is to determine which answer provides better quality overall.

QUESTION:
{question}

ANSWER A:
{answer_a}

ANSWER B:
{answer_b}

Evaluate both answers using the following criteria:

1. CORRECTNESS:
   Is the answer factually accurate and free from misleading information?

2. RELEVANCE:
   Does the answer directly address the given question?

3. COMPLETENESS:
   Does the answer cover the important aspects needed to answer the question?

4. CLARITY:
   Is the answer understandable, logically structured, and clearly expressed?

IMPORTANT INSTRUCTIONS:

- Compare both answers carefully before selecting a winner.
- Do not automatically prefer longer answers.
- Do not prefer an answer simply because it appears first.
- Focus on answer quality rather than writing style alone.
- Penalize factual errors and misleading information.
- Accept different wording if the underlying meaning is correct.
- If both answers are equally good, select TIE.
- If both answers are poor but one is relatively better, select that answer.
- Give an overall score to each answer on a scale of 1 to 5.
- Score 1 means very poor quality.
- Score 5 means excellent quality.
- Ensure the winner is consistent with the scores.
- Explain your decision clearly.

Return only valid JSON in the following format:

{{
    "winner": "A",
    "reasoning": "Answer A is more accurate and complete than Answer B.",
    "overall_score_a": 5.0,
    "overall_score_b": 2.0
}}

The winner must be exactly one of: A, B, TIE.

Do not include markdown code fences or any text outside the JSON.
"""
def build_pairwise_prompt(
    question:str,
    answer_a:str, 
    answer_b:str
)->str:
    return PAIRWISE_EVALUATION_PROMPT.format(
        question=question,
        answer_a=answer_a,
        answer_b=answer_b
    )