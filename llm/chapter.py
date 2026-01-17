from openai import OpenAI
from config.settings import OPENAI_API_KEY, MODEL_NAME

client = OpenAI(api_key=OPENAI_API_KEY)

def generate_chapter(book_title, chapter_title, context_summaries):
    prompt = f"""
    Book Title: {book_title}

    Context Summaries:
    {context_summaries}

    Write full chapter titled: "{chapter_title}"
    Length: 600-900 words
    Style: clear, structured
    """

    resp = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role":"user","content":prompt}]
    )
    return resp.choices[0].message.content
