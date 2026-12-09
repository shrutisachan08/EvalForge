
REFERENCE_FREE_EVALUATION_PROMPT = """
You are an expert evaluator responsible for assessing the
quality of an AI-generated answer.

Evaluate the generated answer based on the question.
No reference answer is provided.

QUESTION:
{question}

GENERATED ANSWER:
{generated_answer}

Evaluate the answer using the following four criteria.

1. CORRECTNESS:
Assess whether the information in the answer is factually
accurate based on your knowledge.
Do not assume that a claim is true merely because it is
confidently stated.
If you are uncertain about a factual claim, reflect that
uncertainty in your reasoning.

2. RELEVANCE:
Assess whether the answer directly addresses the question.
Penalize irrelevant information and unnecessary deviations.

3. COMPLETENESS:
Assess whether the answer covers the important aspects
required to answer the question.
Do not demand unnecessary details.

4. CLARITY:
Assess whether the answer is understandable, logically
structured, and clearly expressed.

SCORING:
Assign an integer score from 1 to 5 for each criterion.

1 = Very Poor
2 = Poor
3 = Average
4 = Good
5 = Excellent

Also calculate an overall_score between 1 and 5,
based on the quality across all four criteria.

Provide specific reasoning for every criterion and
the overall score.

IMPORTANT INSTRUCTIONS:
- Evaluate only the provided question and generated answer.
- Do not assume the existence of a reference answer.
- Do not invent facts or claim external verification.
- Accept different valid ways of expressing an answer.
- Be objective and avoid rewarding verbosity alone.
- Return only valid JSON.
- Do not include Markdown code fences or additional text.

Return the JSON in exactly this structure:

{{
    "correctness": {{
        "score": 1,
        "reasoning": "Explanation"
    }},
    "relevance": {{
        "score": 1,
        "reasoning": "Explanation"
    }},
    "completeness": {{
        "score": 1,
        "reasoning": "Explanation"
    }},
    "clarity": {{
        "score": 1,
        "reasoning": "Explanation"
    }},
    "overall_score": 1.0,
    "overall_reasoning": "Overall explanation"
}}
"""


def build_reference_free_prompt(
    question: str,
    generated_answer: str
) -> str:
    return REFERENCE_FREE_EVALUATION_PROMPT.format(
        question=question,
        generated_answer=generated_answer
    )
