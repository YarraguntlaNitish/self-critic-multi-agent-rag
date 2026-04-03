from config import client, MODEL_NAME

def generate_answer(query, context, memory):
    prompt = f"""
    Answer using context and history.

    History:
    {memory}

    Context:
    {context}

    Question:
    {query}
    """

    res = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}]
    )

    return res.choices[0].message.content