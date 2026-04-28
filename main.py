import pandas as pd
from user_profile import build_user_profiles
from recommender import recommend


df = pd.read_csv("dataset_200.csv")

print("\nDataset Loaded:\n")
print(df.head())


user_profiles = build_user_profiles(df)

print("\n👤 User Profiles:")
print(user_profiles)


user_id = input("\nEnter User ID (U1/U2/U3/U4): ")


results = recommend(user_id, df, user_profiles)

print("\nTop Recommendations for", user_id)
print(results.to_string(index=False))