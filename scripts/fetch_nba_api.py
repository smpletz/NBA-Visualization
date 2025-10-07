# fetch_nba_api.py
from nba_api.stats.static import players
from nba_api.stats.endpoints import playercareerstats
import pandas as pd

p = players.find_players_by_full_name("Andrew Nembhard")
player_id = p[0]["id"]
career = playercareerstats.PlayerCareerStats(player_id=player_id)
df = career.get_data_frames()[0]   # pandas DataFrame of season-level rows
print(df.head())
