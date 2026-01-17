from llm.outline import generate_outline
from db.models import update_outline, get_book
from notifications.notify import notify

def process_outline(book_id):
    book = get_book(book_id).data
    if not book["notes_on_outline_before"]:
        return "PAUSED: Missing notes_on_outline_before"
    
    outline = generate_outline(book["title"], book["notes_on_outline_before"])
    update_outline(book_id, outline)

    notify(
        email="awaheed.ds@gmail.com",
        event="Outline Ready",
        details=f"Book '{book['title']}' outline is ready for editor review."
    )

    return "Outline ready for review"
