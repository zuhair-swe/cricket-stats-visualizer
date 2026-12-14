# Cricket Stats Visualizer

A small Python project that uses **Pandas** and **Matplotlib** to
analyze cricket player data and create charts.

> Note: `players.csv` contains sample data for learning.

## What it does

- Reads player data from `players.csv`
- Calculates runs per match and strike rate for every player
- Finds the top scorer, the bowler with most wickets, and the
  best strike rate (among players who faced at least 1000 balls)
- Creates 3 charts and saves them in the `charts` folder

## Charts

### Total Runs by Player
![Runs by player](charts/runs_by_player.png)

### Total Wickets by Player
![Wickets by player](charts/wickets_by_player.png)

### Runs vs Strike Rate
![Runs vs strike rate](charts/runs_vs_strike_rate.png)

## What I learned

- Creating new calculated columns in Pandas
- Filtering rows with a condition, like `df[df["balls_faced"] >= 1000]`
- Sorting data with `sort_values()`
- Bar charts with `plt.bar()` and scatter charts with `plt.scatter()`
- Adding title, labels and colors to a chart
- Saving charts as pictures with `plt.savefig()`

## How to run

1. Open this folder in VS Code.
2. Open the terminal in VS Code.
3. Install the libraries:

```
pip install pandas matplotlib
```

4. Run the program:

```
python main.py
```

If `python` does not work on your computer, use `py` instead:

```
py -m pip install pandas matplotlib
py main.py
```

The charts will be saved in the `charts` folder. Open the PNG
files to see them.

## Sample output

```
Cricket Stats Visualizer
------------------------
Total players: 10
Top scorer       : Babar Azam - 5800 runs
Most wickets     : Shaheen Afridi - 110 wickets
Best strike rate : Iftikhar Ahmed - 103.0 (min. 1000 balls)

3 charts saved in the charts folder:
- charts/runs_by_player.png
- charts/wickets_by_player.png
- charts/runs_vs_strike_rate.png
```

## Project structure

```
cricket-stats-visualizer/
|-- main.py            # main program
|-- players.csv        # sample player data
|-- charts/            # charts created by the program
|-- requirements.txt   # libraries needed
|-- README.md
```
