from sqlalchemy import create_engine
import pandas as pd

engine = create_engine(
"mysql+pymysql://root:password@localhost/youtube_db"
)

def save_channels(df):

    df.to_sql(
        "channels",
        engine,
        if_exists="append",
        index=False
    )

def load_channels():

    query="SELECT * FROM channels"

    return pd.read_sql(query,engine)


def save_videos(df):

    df.to_sql(
        "videos",
        engine,
        if_exists="append",
        index=False
    )


def load_videos():

    query="SELECT * FROM videos"

    return pd.read_sql(query,engine)