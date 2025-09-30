
import pandas as pd

def disparity_ratio(df, metric, group_col):
    g = df.groupby(group_col)[metric].mean().sort_values()
    if g.empty or g.iloc[-1] == 0:
        return g, None
    return g, g.iloc[0] / g.iloc[-1]

if __name__ == "__main__":
    df = pd.read_csv("data/processed/team_stats_clean.csv")
    g, ratio = disparity_ratio(df, "shot_accuracy", "position")  # adjust group_col
    g.to_csv("outputs/tables/position_metric_means.csv")
    print("Worst/Best ratio:", ratio)
