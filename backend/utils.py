def get_missing_ingredients(recipe_ing, user_ing):
    recipe_set = set(recipe_ing.split(", "))
    user_set = set(user_ing.lower().split())

    missing = list(recipe_set - user_set)
    return missing