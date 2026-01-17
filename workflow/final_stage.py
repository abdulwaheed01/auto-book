from docx import Document
from db.supabase_client import supabase
from notifications.notify import notify

def compile_book(book_id, outfile="book.docx"):
    doc = Document()

    book = supabase.table("books").select("*").eq("id", book_id).single().execute().data
    chapters = supabase.table("chapters").select("*").eq("book_id", book_id).order("chapter_index").execute().data

    doc.add_heading(book["title"], level=0)

    for c in chapters:
        doc.add_heading(c["chapter_title"], level=1)
        doc.add_paragraph(c["chapter_text"])

    doc.save(outfile)

    notify(
        email="awaheed.ds@gmail.com",
        event="Final Draft Compiled",
        details=f"Output file generated: {outfile}"
    )

    return outfile
