from config import client, MODEL_NAME

def critic_agent(query, answer, context):
    prompt = f"""
    You are a strict AI evaluator.

    Evaluate the answer based on:
    - Correctness
    - Completeness
    - Hallucination
    - Clarity

    Context:
    {context}

    Question:
    {query}

    Answer:
    {answer}

    Output format:
    Score: <0-10>
    Issues:
    Suggestions:
    """

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content