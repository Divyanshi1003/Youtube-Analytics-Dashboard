import sqlite3

DB_NAME = "youtube_analytics.db"

# ---------------- DATABASE CONNECTION ----------------

def get_connection():
    return sqlite3.connect(DB_NAME)


# ---------------- CREATE TABLES ----------------

def create_tables():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS channels(
        channel_id TEXT PRIMARY KEY,
        channel_name TEXT,
        subscriber_count INTEGER,
        video_count INTEGER,
        view_count INTEGER
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS videos(
        video_id TEXT,
        channel_id TEXT,
        title TEXT,
        view_count INTEGER,
        like_count INTEGER,
        comment_count INTEGER,
        published_at TEXT
    )
    """)

    conn.commit()
    conn.close()


# ---------------- SAVE CHANNEL ----------------

def save_channel_to_db(channel_data):

    conn = get_connection()

    conn.execute("""
    INSERT OR REPLACE INTO channels
    (channel_id, channel_name, subscriber_count, video_count, view_count)
    VALUES (?, ?, ?, ?, ?)
    """, (
        channel_data["channel_id"],
        channel_data["channel_name"],
        channel_data["subscriber_count"],
        channel_data["video_count"],
        channel_data["view_count"]
    ))

    conn.commit()
    conn.close()


# ---------------- SAVE VIDEOS ----------------

def save_videos_to_db(videos_df, channel_id):

    conn = get_connection()

    for _, row in videos_df.iterrows():

        conn.execute("""
        INSERT INTO videos
        (video_id, channel_id, title, view_count, like_count, comment_count, published_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            row.get("video_id"),
            channel_id,
            row.get("title"),
            row.get("view_count"),
            row.get("like_count"),
            row.get("comment_count"),
            row.get("published_at")
        ))

    conn.commit()
    conn.close()