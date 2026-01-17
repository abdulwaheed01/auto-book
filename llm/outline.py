from openai import OpenAI
from config.settings import OPENAI_API_KEY, MODEL_NAME

client = OpenAI(api_key=OPENAI_API_KEY)

def generate_outline(title, notes_before):
    prompt = f"""
    Title: {title}
    Editor Notes: {notes_before}

    Write detailed chapter outline with 10-12 chapters and descriptions.
    Output as JSON list: 
    [{{"title": "...", "desc": "..."}}]
    """
    resp = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role":"user", "content": prompt}]
    )
    return resp.choices[0].message.content
