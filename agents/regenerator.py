from config import client, MODEL_NAME

def regenerate_answer(query, context):
    prompt = f"""
    Generate a NEW answer.

    Context: {context}
    Question: {query}
    """

    res = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}]
    )

    return res.choices[0].message.content