import pandas as pd

# Load dataset
df = pd.read_csv("recipes.csv")

# Clean
df["name"] = df["name"].fillna("").str.lower()
df["prep_time"] = pd.to_numeric(df["prep_time"], errors="coerce")
# CLEAN DATA (IMPORTANT FIX)
df["prep_time"] = df["prep_time"].fillna(0)   # 🔥 FIX NaN ISSUE

def recommend_recipes(user_input):

    # ✅ Case-safe + clean
    user_input = user_input.strip().lower()

    # ✅ Multi-word search (supports "paneer butter")
    filtered = df[df["name"].str.contains(user_input, na=False)]

    # ✅ Handle no results
    if filtered.empty:
        return [{"name": "No recipes found"}]

    # ✅ Sort by prep time (fast recipes first)
    filtered = filtered.sort_values(by="prep_time")

    results = []

    for _, row in filtered.head(20).iterrows():

        results.append({
            "name": row["name"].title(),
            "image": row["image_url"],
            "cuisine": row["cuisine"],
            "course": row["course"],
            "diet": row["diet"],
            "prep_time": row["prep_time"]
        })

    return results