
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

# Load the same MLB data used in our Malloy dashboard.
df = pd.read_csv(
    "datasets/mlb-world-series/mlb_team_analysis.csv"
)

# Use earlier seasons to train and later seasons to test.
train = df[df["season"].between(2020, 2023)]
test = df[df["season"].between(2024, 2025)]

print("Training team-seasons:", len(train))
print("Testing team-seasons:", len(test))
print("Training World Series finalists:", train["made_world_series"].sum())
print("Testing World Series finalists:", test["made_world_series"].sum())


# MODEL A: Winning percentage only
features_a = ["win_pct"]

model_a = make_pipeline(
    StandardScaler(),
    LogisticRegression(max_iter=1000)
)

model_a.fit(
    train[features_a],
    train["made_world_series"]
)

# Estimate each test team's probability of reaching the World Series.
test = test.copy()
test["prob_model_a"] = model_a.predict_proba(
    test[features_a]
)[:, 1]

print("\nMODEL A — Top 5 predicted World Series contenders")
print(
    test.sort_values("prob_model_a", ascending=False)[
        ["season", "team_name", "win_pct",
         "made_world_series", "prob_model_a"]
    ].head(5).to_string(index=False)
)


# MODEL B: Winning percentage + offense + pitching + run differential
features_b = ["win_pct", "ops", "era", "run_differential"]

model_b = make_pipeline(
    StandardScaler(),
    LogisticRegression(max_iter=1000)
)

model_b.fit(
    train[features_b],
    train["made_world_series"]
)

test["prob_model_b"] = model_b.predict_proba(
    test[features_b]
)[:, 1]

print("\nMODEL B — Top 5 predicted World Series contenders")
print(
    test.sort_values("prob_model_b", ascending=False)[
        ["season", "team_name", "win_pct", "ops", "era",
         "run_differential", "made_world_series", "prob_model_b"]
    ].head(5).to_string(index=False)
)


# Compare the top two predicted teams in each test season.
print("\nMODEL COMPARISON — TOP 2 TEAMS PER SEASON")

for model_name, probability_column in [
    ("Model A", "prob_model_a"),
    ("Model B", "prob_model_b")
]:
    top_teams = (
        test.sort_values(probability_column, ascending=False)
        .groupby("season")
        .head(2)
        .sort_values(["season", probability_column],
                     ascending=[True, False])
    )

    correct = int(top_teams["made_world_series"].sum())
    total_finalists = int(test["made_world_series"].sum())

    print(f"\n{model_name}")
    print(
        top_teams[
            ["season", "team_name", "made_world_series"]
        ].to_string(index=False)
    )
    print(f"Correct finalists: {correct} of {total_finalists}")
    print(f"Top-2 recall: {correct / total_finalists:.1%}")


# Save both models' predictions for dashboard analysis.
test.to_csv(
    "datasets/mlb-world-series/model_predictions.csv",
    index=False
)

print("\nSaved model_predictions.csv successfully.")


# Save yearly model performance for the dashboard.
results = []

for year in [2024, 2025]:
    year_data = test[test["season"] == year]

    top_a = year_data.nlargest(2, "prob_model_a")
    top_b = year_data.nlargest(2, "prob_model_b")

    results.append({
        "season": year,
        "model_a_correct": int(top_a["made_world_series"].sum()),
        "model_b_correct": int(top_b["made_world_series"].sum()),
        "actual_finalists": int(year_data["made_world_series"].sum())
    })

performance = pd.DataFrame(results)
performance["model_a_recall"] = (
    performance["model_a_correct"] / performance["actual_finalists"]
)
performance["model_b_recall"] = (
    performance["model_b_correct"] / performance["actual_finalists"]
)

performance.to_csv(
    "datasets/mlb-world-series/model_performance.csv",
    index=False
)

print("\nYEARLY MODEL PERFORMANCE")
print(performance.to_string(index=False))

