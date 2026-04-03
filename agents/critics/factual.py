from config import client, MODEL_NAME
from utils.parser import safe_json_loads
import json

def factual_critic(query, answer, context):
    prompt = f"""
    Evaluate factual accuracy.
    STRICT RULE:
    - Output MUST be valid JSON
    - Do NOT include explanation
    - Do NOT include markdown
    - Do NOT include backticks
    Return ONLY valid JSON. No text before or after.

    Format:
    {{
        "score": <0-10>,
        "issues": ["..."],
        "suggestions": ["..."]
    }}

    Answer:
    {answer}
    """

    res = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}]
    )

    content = res.choices[0].message.content.strip()

    return safe_json_loads(content)