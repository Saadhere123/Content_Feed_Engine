import pandas as pd

weights = {
    "view": 1,
    "click": 2,
    "like": 3,
    "share": 4
}

def build_user_profiles(df):
    user_profiles = {}

    for _, row in df.iterrows():
        user = row["user_id"]
        category = row["category"]
        interaction = row["interaction"]

        score = weights.get(interaction, 0)

        if user not in user_profiles:
            user_profiles[user] = {}

        if category not in user_profiles[user]:
            user_profiles[user][category] = 0

        user_profiles[user][category] += score

    return user_profiles