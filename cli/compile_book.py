from workflow.final_stage import compile_book

book_id = input("Book ID: ")
outfile = input("Output filename (.docx): ")

res = compile_book(book_id, outfile)
print("Book compiled:", res)
