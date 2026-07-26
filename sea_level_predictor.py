import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np


def draw_plot():
    # Import data
    df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    plt.scatter(
        df["Year"],
        df["CSIRO Adjusted Sea Level"]
    )

    # First line of best fit
    result = linregress(
        df["Year"],
        df["CSIRO Adjusted Sea Level"]
    )

    years = np.arange(
        df["Year"].min(),
        2051
    )

    plt.plot(
        years,
        result.slope * years +
        result.intercept,
        "r"
    )

    # Second line of best fit (2000 onward)
    recent_df = df[df["Year"] >= 2000]

    result_recent = linregress(
        recent_df["Year"],
        recent_df["CSIRO Adjusted Sea Level"]
    )

    years_recent = np.arange(
        2000,
        2051
    )

    plt.plot(
        years_recent,
        result_recent.slope *
        years_recent +
        result_recent.intercept,
        "g"
    )

    # Labels and title
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")

    # Save and return figure
    plt.savefig("sea_level_plot.png")
    return plt.gca()
