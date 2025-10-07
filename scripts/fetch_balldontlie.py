# fetch_balldontlie.py
import requests, time, os, json
import pandas as pd
from pathlib import Path
from tqdm import tqdm

RAW_DIR = Path("data/raw/balldontlie")
RAW_DIR.mkdir(parents=True, exist_ok=True)
BASE = "https://www.balldontlie.io/api/v1"

def search_player(name):
    r = requests.get(f"{BASE}/players", params={"search": name})
    r.raise_for_status()
    data = r.json()["data"]
    if not data:
        raise ValueError("Player not found")
    # pick best match (improve logic if needed)
    return data[0]  # contains 'id', 'first_name', 'last_name', team, etc.

def fetch_stats_for_player(player_id, seasons=None):
    all_rows = []
    page = 1
    while True:
        params = {"player_ids[]": player_id, "per_page": 100, "page": page}
        if seasons:
            params["seasons[]"] = seasons
        r = requests.get(f"{BASE}/stats", params=params)
        r.raise_for_status()
        j = r.json()
        all_rows.extend(j["data"])
        if not j["meta"]["next_page"]:
            break
        page += 1
        time.sleep(0.5)  # polite
    return pd.DataFrame(all_rows)

if __name__ == "__main__":
    player = search_player("Andrew Nembhard")
    player_id = player["id"]
    print("Found:", player)
    df = fetch_stats_for_player(player_id)  # all game stats (can aggregate later)
    # save raw
    with open(RAW_DIR / f"player_{player_id}_stats.json", "w") as f:
        f.write(df.to_json(orient="records"))
    print("Rows:", len(df))
