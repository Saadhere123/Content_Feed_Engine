import pandas as pd

def recommend(user_id, df, user_profiles, top_n=5):
    if user_id not in user_profiles:
        return []

    user_pref = user_profiles[user_id]

    
    df["score"] = df["category"].apply(lambda x: user_pref.get(x, 0))

    interacted = df[df["user_id"] == user_id]["content_id"].tolist()

    recommendations = df[~df["content_id"].isin(interacted)]

    recommendations = recommendations.sort_values(by="score", ascending=False)

    return recommendations[["content_id", "category"]].drop_duplicates().head(top_n)