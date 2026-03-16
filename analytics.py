import pandas as pd

def engagement_rate(df):

    df["Engagement"] = (
        (df["Likes"] + df["Comments"])
        / df["Views"]
    ) * 100

    return df


def top_videos(df):

    return df.sort_values(
        "Views",
        ascending=False
    ).head(10)


def channel_growth(df):

    return df.groupby(
        "Channel"
    )["Views"].sum().reset_index()