import json

def safe_json_loads(text):
    try:
        return json.loads(text)
    except:
        # Try to extract JSON from messy output
        try:
            start = text.find("{")
            end = text.rfind("}") + 1
            return json.loads(text[start:end])
        except:
            return {
                "score": 5,
                "issues": ["Parsing failed"],
                "suggestions": ["Model did not return proper JSON"]
            }