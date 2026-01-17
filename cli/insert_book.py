from db.models import insert_book

title = "Automated Book Systems"
notes_before = "Focus on modular automation and LLM workflows"

result = insert_book(title, notes_before)
print(result)
print("Book inserted with ID:", result.data[0]["id"])