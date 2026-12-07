
REFERENCE_EVALUATION_PROMPT = """
You are an expert evaluator assessing the quality of an AI-generated answer.

Your task is to evaluate the generated answer by comparing it
with the reference answer and considering the original question.

QUESTION:
{question}

REFERENCE ANSWER:
{reference_answer}

GENERATED ANSWER:
{generated_answer}

Evaluate the generated answer using these four criteria:

1. CORRECTNESS:
Does the generated answer provide factually accurate information
consistent with the reference answer?

2. RELEVANCE:
Does the generated answer directly address the original question?

3. COMPLETENESS:
Does the generated answer cover the important information
needed to answer the question?

4. CLARITY:
Is the generated answer clear, understandable, and well-structured?

SCORING SCALE:
1 = Very poor
2 = Poor
3 = Partially satisfactory
4 = Good
5 = Excellent

For every criterion:
- Provide an integer score between 1 and 5.
- Explain the reason for the assigned score.

Also provide:
- An overall score between 1 and 5.
- A concise explanation of the overall evaluation.

Important instructions:
- Do not reward an answer merely because it uses the same wording
  as the reference.
- Accept valid paraphrasing.
- Do not penalize relevant, factually correct additional information.
- Do not assume that information absent from the reference is false.
- Base your judgment on the question, reference, and generated answer.

Return the evaluation as valid JSON with this exact structure:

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

Return only JSON. Do not include Markdown code fences.
"""
def build_reference_prompt(question:str,reference_answer:str,generated_answer:str)->str:
    return REFERENCE_EVALUATION_PROMPT.format(
        question=question,
        reference_answer=reference_answer,
        generated_answer=generated_answer
    )