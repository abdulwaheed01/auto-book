from workflow.outline_stage import process_outline
from workflow.chapter_stage import process_chapter
from workflow.final_stage import compile_book

# Demo flow
book_id = "YOUR_BOOK_ID"

process_outline(book_id)

# For each chapter after review
process_chapter(book_id, 1, "What is Automation?")
process_chapter(book_id, 2, "LLMs in Workflows")

compile_book(book_id)
