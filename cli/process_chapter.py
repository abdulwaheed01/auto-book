from workflow.chapter_stage import process_chapter

book_id = input("Book ID: ")
index = int(input("Chapter index: "))
title = input("Chapter title: ")

res = process_chapter(book_id, index, title)
print(res)
