import json
from db.supabase_client import supabase
from workflow.chapter_stage import process_chapter

book_id = input("Book ID: ")

book = supabase.table("books").select("*").eq("id", book_id).single().execute().data
outline = json.loads(book["outline"])

for idx, ch in enumerate(outline, start=1):
    title = ch["title"]
    print(f"\n=== Generating Chapter {idx}: {title} ===")
    process_chapter(book_id, idx, title)
