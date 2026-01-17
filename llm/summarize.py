from openai import OpenAI
from config.settings import OPENAI_API_KEY, MODEL_NAME

client = OpenAI(api_key=OPENAI_API_KEY)

def summarize_chapter(text):
    prompt = "Summarize into 5 bullet points:\n" + text
    resp = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role":"user","content":prompt}]
    )
    return resp.choices[0].message.content
