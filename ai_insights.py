def generate_insight(df):

    top = df.sort_values(
        "Subscribers",
        ascending=False
    ).iloc[0]

    insight = f"""

Top Channel: {top['Channel_Name']}

This channel has highest subscribers.

Recommendation:
Upload more high engagement videos.

Focus on trending topics.

"""

    return insight