from llm.chapter import generate_chapter
from llm.summarize import summarize_chapter
from notifications.notify import notify
from db.models import insert_chapter, update_chapter_summary, get_chapter_summaries

def process_chapter(book_id, index, chapter_title):
    context = ""
    summaries = get_chapter_summaries(book_id).data
    if summaries:
        context = "\n".join([s["chapter_summary"] for s in summaries])

    chapter_text = generate_chapter(book_id, chapter_title, context)
    result = insert_chapter(book_id, index, chapter_title, chapter_text)
    chapter_id = result.data[0]["id"]

    summ = summarize_chapter(chapter_text)
    update_chapter_summary(chapter_id, summ)

    notify(
        email="awaheed.ds@gmail.com",
        event="Waiting for Chapter Notes",
        details=f"Chapter {chapter_id} '{chapter_title}' awaiting editor feedback."
    )

    return "Chapter generated, summary stored"
