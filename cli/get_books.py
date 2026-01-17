from db.supabase_client import supabase

res = supabase.table("books").select("*").execute()
print("Books:")
for b in res.data:
    print(b["id"], "-", b["title"])