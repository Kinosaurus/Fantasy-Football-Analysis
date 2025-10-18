import requests
import pandas as pd

# Set Header
headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/119.0.6045.300 Safari/537.36"
    )
}

# Sending HTTP Request to Obtain FPL Data
raw_fpl_data = requests.get("https://fantasy.premierleague.com/api/bootstrap-static/", headers=headers, verify=False)
fpl_data = raw_fpl_data.json()

print(fpl_data.keys())


# Troubleshooting
# for key in fpl_data.keys():
#     print(fpl_data[key])
#     input()

# print(fpl_data["chips"])
# # print(fpl_data["elements"])

# print(fpl_data["game_config"]["scoring"])

# print(fpl_data["elements"][0])

# print(fpl_data["elements"][0].keys())

# Minimum Minutes (75% of all available minutes)
current_gameweek = float(fpl_data["chips"][-1]["id"])
min_minutes = current_gameweek * 90 * 0.75

# Finding total number of football players in database
id_list = list(int(x["id"]) for x in fpl_data["elements"])

# Name
name_list = list(x["web_name"] for x in fpl_data["elements"])

# Minutes
minutes_list = list(float(x["minutes"]) for x in fpl_data["elements"])

# Saves
saves_list = list(float(x["saves"]) for x in fpl_data["elements"])

# CBI
cbi_list = list(float(x["clearances_blocks_interceptions"]) for x in fpl_data["elements"])

# Recoveries
recoveries_list = list(float(x["recoveries"]) for x in fpl_data["elements"])

# Tackles
tackles_list = list(float(x["tackles"]) for x in fpl_data["elements"])

# DC
dc_list = list(float(x["defensive_contribution"]) for x in fpl_data["elements"])

# BPS
bps_list = list(float(x["bps"]) for x in fpl_data["elements"])

# xG
xG_list = list(float(x["expected_goals"]) for x in fpl_data["elements"])

#xA
xA_list = list(float(x["expected_assists"]) for x in fpl_data["elements"])

# xGI
xGI_list = list(float(x["expected_goal_involvements"]) for x in fpl_data["elements"])

# xGC
xGC_list = list(float(x["expected_goals_conceded"]) for x in fpl_data["elements"])

# Dict of Metrics
cleaned_data={"id": id_list,
              "name": name_list,
              "minutes": minutes_list,
              "saves": saves_list,
             "cbi": cbi_list,
             "recoveries": recoveries_list,
             "tackles": tackles_list,
             "dc": dc_list,
             "bps": bps_list,
             "xG": xG_list,
             "xA": xA_list,
             "xGI": xGI_list,
             "xGC": xGC_list}

# Pandas Dataframe for Chosen Metrics
FPL_DF = pd.DataFrame(cleaned_data)

print(FPL_DF)

# Pandas Dataframe - sorted by Most Defensive Contributions
dc_sort = FPL_DF.sort_values(by="dc", ascending=False)
dc_top_30 = dc_sort[:30]
print(f"Players with Top 30 Defensive Contributions\n{dc_top_30}\n\n")

# Pandas Dataframe - sorted by Most Bonus Points
bps_sort = FPL_DF.sort_values(by="bps", ascending=False)
bps_top_30 = bps_sort[:30]
print(f"Players with Top 30 Bonus Points\n{bps_top_30}\n\n")

# Pandas Dataframe - sorted by Most Expected Goal Involvements
xGI_sort = FPL_DF.sort_values(by="xGI", ascending=False)
xGI_top_30 = xGI_sort[:30]
print(f"Players with Top 30 xGI\n{xGI_top_30}\n\n")

# Pandas Dataframe - sorted by Most Expected Goals
xG_sort = FPL_DF.sort_values(by="xG", ascending=False)
xG_top_30 = xG_sort[:30]
print(f"Players with Top 30 xG\n{xG_top_30}\n\n")

# Pandas Dataframe - sorted by Most Expected Assists
xA_sort = FPL_DF.sort_values(by="xA", ascending=False)
xA_top_30 = xA_sort[:30]
print(f"Players with Top 30 xA\n{xA_top_30}\n\n")

# Pandas Dataframe - sorted by Least Goals Conceded (Min 3/4 of all games played)
xGC_sort = FPL_DF.sort_values(by="xGC", ascending=True)
xGC_sort = xGC_sort.loc[(xGC_sort["xGC"] != 0.0) & (xGC_sort["minutes"] >= min_minutes)]
xGC_top_30 = xGC_sort[:30]
print(f"Players with Bottom 30 xGC\n{xGC_top_30}\n\n")

# Pandas Dataframe - sorted by Least Goals Conceded (Goalkeepers)
gk_xGC_sort = xGC_sort.loc[xGC_sort["saves"] > 0]
gk_xGC_top_30 = gk_xGC_sort[:30]
print(f"Goalies with Bottom 30 xGC\n{gk_xGC_top_30}\n\n")