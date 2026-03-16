import pandas as pd

def compare_channels(df,channels):

    comp = df[
        df["Channel_Name"].isin(channels)
    ]

    return comp


def benchmark(df):

    avg = df["Engagement"].mean()

    df["Benchmark"] = df["Engagement"].apply(

        lambda x: "Above Avg"
        if x > avg
        else "Below Avg"
    )

    return df