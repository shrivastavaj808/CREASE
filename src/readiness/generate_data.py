"""CREASE synthetic data generator - Part A: players and daily training load.
Every value here is made up (decision D3). No real player is represented."""

from pathlib import Path

import numpy as np
import pandas as pd

#----Settings----
SEED = 42
N_PLAYERS = 60
N_DAYS = 120 
START_DATE = "2027-04-01"

ROLES = ["fast_bowler", "spin_bowler", "batter", "all_rounder", "wicketkeeper"]
ROLE_SHARES = [0.25, 0.15, 0.30, 0.20, 0.10]

SEX_SHARES = {"male": 0.85, "female": 0.15}

# Average balls bowled: (training day, match day)
BALLS = {
    "fast_bowler": (36, 48),
    "spin_bowler": (48, 60),
    "all_rounder": (24, 30),
    "batter": (0, 0),
    "wicketkeeper": (0, 0),
}

ROOT = Path(__file__).resolve().parents[2]  # project folder (CREASE)
DATA_DIR = ROOT / "data"

rng = np.random.default_rng(SEED)

#----Players----
def make_players():
    return pd.DataFrame(
        {
            "player_id": [f"P{i:03d}" for i in range(1, N_PLAYERS + 1)],
            "sex": rng.choice(list(SEX_SHARES), size=N_PLAYERS, p=list(SEX_SHARES.values())),
            "age": rng.integers(16, 37, size=N_PLAYERS),
            "role": rng.choice(ROLES, size=N_PLAYERS, p=ROLE_SHARES),
        }
    )


#----Daily Load----
def make_daily_load(players):
    dates = pd.date_range(START_DATE, periods=N_DAYS, freq="D")
    busy_weeks = set(rng.choice(N_DAYS // 7 + 1, size=4, replace=False))

    rows = []
    for p in players.itertuples():
        for day in dates:
            week = (day - dates[0]).days // 7
            busy = week in busy_weeks
            rest_day = day.day_of_week == 6 and not busy
            match_day = day.day_of_week == 5 or (busy and day.day_of_week ==2)

            if rest_day:
                minutes = rpe = balls = sprint_m = 0
            else:
                minutes = rng.normal(180 if match_day else 90, 20)
                rpe = rng.normal(7 if match_day else 5, 1.2)
                avg_balls = BALLS[p.role][1 if match_day else 0]
                balls = rng.normal(avg_balls, avg_balls * 0.2) if avg_balls else 0
                sprint_m = rng.normal(600 if match_day else 350,100)

            rows.append(
                {
                    "player_id": p.player_id,
                    "date": day.date(),
                    "match_day": match_day,
                    "minutes": max(0, round(minutes)),
                    "rpe": int(np.clip(round(rpe), 0, 10)),
                    "balls_bowled": max(0, round(balls)),
                    "sprint_m": max(0, round(sprint_m)),
                }
            )
    return pd.DataFrame(rows)

#----Run----
if __name__ == "__main__":
    DATA_DIR.mkdir(exist_ok=True)

    players = make_players()
    load = make_daily_load(players)

    players.to_csv(DATA_DIR / "players.csv", index=False)
    load.to_csv(DATA_DIR / "daily_load.csv", index=False)

    print(f"Saved {len(players)} players and {len(load)} daily rows to {DATA_DIR}")
    print(players["sex"].value_counts().to_string())
    by_role = load.merge(players, on="player_id").groupby("role")["balls_bowled"].mean()
    print(by_role.round(1).to_string())