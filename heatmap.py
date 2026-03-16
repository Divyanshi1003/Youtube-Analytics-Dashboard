import pandas as pd

def create_heatmap(df):

    df["Hour"] = pd.to_datetime(
        df["Published"]
    ).dt.hour

    df["Day"] = pd.to_datetime(
        df["Published"]
    ).dt.day_name()

    heat = df.pivot_table(

        index="Day",
        columns="Hour",
        values="Views",
        aggfunc="sum"

    )

    return heat