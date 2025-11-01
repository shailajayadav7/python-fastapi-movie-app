from backend.core.supabase_client import supabase

def get_all_movies():
    return supabase.table("movies").select("*").execute().data or []

def get_movie_by_id(movie_id: int):
    data = supabase.table("movies").select("*").eq("id", movie_id).execute().data
    return data[0] if data else None

def insert_movie(movie_data: dict):
    data = supabase.table("movies").insert(movie_data).execute().data
    return data[0] if data else None

def update_movie(movie_id: int, movie_data: dict):
    data = supabase.table("movies").update(movie_data).eq("id", movie_id).execute().data
    return data[0] if data else None

def delete_movie(movie_id: int):
    return supabase.table("movies").delete().eq("id", movie_id).execute()
