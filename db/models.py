from db.supabase_client import supabase

def insert_book(title, notes_before):
    return supabase.table("books").insert({
        "title": title,
        "notes_on_outline_before": notes_before,
        "status_outline_notes": "pending"
    }).execute()

def update_outline(book_id, outline):
    return supabase.table("books").update({
        "outline": outline,
        "status_outline_notes": "pending_review"
    }).eq("id", book_id).execute()

def get_book(book_id):
    return supabase.table("books").select("*").eq("id", book_id).single().execute()

def insert_chapter(book_id, index, title, text):
    return supabase.table("chapters").insert({
        "book_id": book_id,
        "chapter_index": index,
        "chapter_title": title,
        "chapter_text": text,
        "chapter_notes_status": "pending_review"
    }).execute()

def update_chapter_summary(chapter_id, summary):
    return supabase.table("chapters").update({
        "chapter_summary": summary
    }).eq("id", chapter_id).execute()

def get_chapter_summaries(book_id):
    return supabase.table("chapters").select("chapter_summary").eq("book_id", book_id).order("chapter_index").execute()
