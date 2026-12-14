# Cricket Stats Visualizer
# This program uses Pandas to read cricket player data and
# Matplotlib to make charts (graphs) from it.
# Charts are saved as pictures in the "charts" folder.

import pandas as pd
import matplotlib.pyplot as plt


def main():
    df = pd.read_csv("players.csv")

    # Make two new columns:
    # runs_per_match = total runs divided by matches
    # strike_rate = runs per 100 balls
    df["runs_per_match"] = df["runs"] / df["matches"]
    df["strike_rate"] = df["runs"] / df["balls_faced"] * 100

    print("Cricket Stats Visualizer")
    print("------------------------")
    print("Total players:", len(df))

    # idxmax() gives the row number of the biggest value.
    # df.loc[row, "player"] gives the player name of that row.
    top_scorer_row = df["runs"].idxmax()
    top_bowler_row = df["wickets"].idxmax()

    # For strike rate, only compare proper batters
    # (players who faced at least 1000 balls). 
    batters = df[df["balls_faced"] >= 1000]
    best_strike_row = batters["strike_rate"].idxmax()

    print("Top scorer       :", df.loc[top_scorer_row, "player"],
          "-", df["runs"].max(), "runs")
    print("Most wickets     :", df.loc[top_bowler_row, "player"],
          "-", df["wickets"].max(), "wickets")
    print("Best strike rate :", df.loc[best_strike_row, "player"],
          "-", round(batters["strike_rate"].max(), 1),
          "(min. 1000 balls)")

    # Sort players by runs, biggest first, for the chart
    df_by_runs = df.sort_values("runs", ascending=False)

    # Chart 1: Bar chart of runs by player
    # figsize means the size of the picture (width, height)
    plt.figure(figsize=(10, 5))
    plt.bar(df_by_runs["player"], df_by_runs["runs"], color="green")
    plt.title("Total Runs by Player")
    plt.xlabel("Player")
    plt.ylabel("Runs")
    plt.xticks(rotation=30)      # tilt player names so they fit
    plt.tight_layout()           # adjust spacing automatically
    plt.savefig("charts/runs_by_player.png")
    plt.close()                  # close this chart before the next one

    # Chart 2: Bar chart of wickets by player
    df_by_wickets = df.sort_values("wickets", ascending=False)

    plt.figure(figsize=(10, 5))
    plt.bar(df_by_wickets["player"], df_by_wickets["wickets"], color="darkgreen")
    plt.title("Total Wickets by Player")
    plt.xlabel("Player")
    plt.ylabel("Wickets")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig("charts/wickets_by_player.png")
    plt.close()

    # Chart 3: Scatter chart - every dot is one player.
    # It shows who scores more runs and who scores faster.
    plt.figure(figsize=(9, 5))
    plt.scatter(df["runs"], df["strike_rate"], color="green")

    # Write every player's name next to his dot
    for index, row in df.iterrows():
        plt.text(row["runs"], row["strike_rate"], " " + row["player"],
                 fontsize=8)

    plt.title("Runs vs Strike Rate")
    plt.xlabel("Total Runs")
    plt.ylabel("Strike Rate")
    plt.xlim(0, 6800)   # extra space on the right for player names
    plt.tight_layout()
    plt.savefig("charts/runs_vs_strike_rate.png")
    plt.close()

    print("")
    print("3 charts saved in the charts folder:")
    print("- charts/runs_by_player.png")
    print("- charts/wickets_by_player.png")
    print("- charts/runs_vs_strike_rate.png")


main()
