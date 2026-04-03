from config import client, MODEL_NAME

def refine_answer(query, answer, feedback, context):
    prompt = f"""
    Improve answer using feedback.

    Context: {context}
    Question: {query}
    Answer: {answer}
    Feedback: {feedback}
    """

    res = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}]
    )

    return res.choices[0].message.content