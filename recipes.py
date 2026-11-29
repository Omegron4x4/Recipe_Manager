#Default recipes
def get_default_recipes():
  return [
    #Vegan Recipes (3)
          {"name": "Classic Swiss Roesti",
           "portions": 2,
           "ingredients": [
             {"name": "Potato", "quantity": 500, "unit":"g"},
             {"name": "Rapeseed oil", "quantity": 30, "unit": "ml"},
             {"name": "Onion", "quantity": 80, "unit": "g"},
             {"name": "Salt", "quantity": 5, "unit": "g"},],},
         
          {"name": "Tomato Basil Pasta",
           "portions": 2,
           "ingredients": [
             {"name": "Spaghetti", "quantity": 200, "unit": "g"},
             {"name": "Tomato sauce", "quantity": 250, "unit": "ml"},
             {"name": "Olive oil", "quantity": 20, "unit": "ml"},
             {"name": "Garlic", "quantity": 10, "unit": "g"},
             {"name": "Basil", "quantity": 10, "unit": "g"},],}, 
          
          {"name": "Lentil Vegetable Soup",
           "portions": 4,
           "ingredients": [
             {"name": "Lentils", "quantity": 200, "unit": "g"},
             {"name": "Carrot", "quantity": 150, "unit": "g"},
             {"name": "Potato", "quantity": 200, "unit": "g"},
             {"name": "Leek", "quantity": 100, "unit": "g"},
             {"name": "Vegetable broth", "quantity": 800, "unit": "ml"},
             {"name": "Olive oil", "quantity": 15, "unit": "ml"},],},

    #Vegetarian Recipes (4)
          {"name": "Swiss Cheese Fondue",
           "portions": 2,
           "ingredients": [
             {"name": "Gruyere", "quantity": 200, "unit": "g"},
             {"name": "Emmental", "quantity": 200, "unit": "g"},
             {"name": "White wine", "quantity": 150, "unit": "ml"},
             {"name": "Bread", "quantity": 300, "unit": "g"},
             {"name": "Garlic", "quantity": 5, "unit": "g"},],},

          {"name": "Bircher Muesli",
           "portions": 2,
           "ingredients": [
             {"name": "Oats", "quantity": 100, "unit": "g"},
             {"name": "Milk", "quantity": 200, "unit": "ml"},
             {"name": "Yogurt", "quantity": 150, "unit": "g"},
             {"name": "Apple", "quantity": 150, "unit": "g"},
             {"name": "Hazelnut", "quantity": 30, "unit": "g"},
             {"name": "Honey", "quantity": 20, "unit": "g"},],},

          {"name": "Caprese Salad",
           "portions": 2,
           "ingredients": [
             {"name": "Tomato", "quantity": 300, "unit": "g"},
             {"name": "Mozzarella", "quantity": 200, "unit": "g"},
             {"name": "Olive oil", "quantity": 20, "unit": "ml"},
             {"name": "Balsamic vinegar", "quantity": 15, "unit": "ml"},
             {"name": "Basil", "quantity": 10, "unit": "g"},],},

          {"name": "Mushroom Risotto",
           "portions": 2,
           "ingredients": [
             {"name": "Risotto rice", "quantity": 180, "unit": "g"},
             {"name": "Mushroom", "quantity": 200, "unit": "g"},
             {"name": "Onion", "quantity": 60, "unit": "g"},
             {"name": "Butter", "quantity": 30, "unit": "g"},
             {"name": "Parmesan", "quantity": 50, "unit": "g"},
             {"name": "Vegetable broth", "quantity": 500, "unit": "ml"},],},

    #Meat Recipes (3)
          {"name": "Zurich-Style Veal in Cream Sauce",
           "portions": 2,
           "ingredients": [
             {"name": "Veal", "quantity": 300, "unit": "g"},
             {"name": "Mushroom", "quantity": 150, "unit": "g"},
             {"name": "Onion", "quantity": 60, "unit": "g"},
             {"name": "Cream", "quantity": 200, "unit": "ml"},
             {"name": "White wine", "quantity": 100, "unit": "ml"},
             {"name": "Butter", "quantity": 20, "unit": "g"},],},

          {"name": "Spaghetti Bolognese",
           "portions": 4,
           "ingredients": [
             {"name": "Spaghetti", "quantity": 400, "unit": "g"},
             {"name": "Minced beef", "quantity": 400, "unit": "g"},
             {"name": "Tomato sauce", "quantity": 400, "unit": "ml"},
             {"name": "Onion", "quantity": 100, "unit": "g"},
             {"name": "Carrot", "quantity": 100, "unit": "g"},
             {"name": "Olive oil", "quantity": 20, "unit": "ml"},],},

          {"name": "Cervelat Cheese Salad",
           "portions": 2,
           "ingredients": [
             {"name": "Cervelat", "quantity": 200, "unit": "g"},
             {"name": "Emmental", "quantity": 100, "unit": "g"},
             {"name": "Onion", "quantity": 50, "unit": "g"},
             {"name": "Cucumber", "quantity": 100, "unit": "g"},
             {"name": "Rapeseed oil", "quantity": 20, "unit": "ml"},
             {"name": "Vinegar", "quantity": 15, "unit": "ml"},],}]


# Userstory 1
# Validate and add a new recipe dictionary to the recipes list
def add_recipe(recipes, name, portions, ingredient_list):
  #Validate and add a new recipe dictionary to the recipe dictionary to the recipes list.#
  cleaned_name = name.strip()
  if cleaned_name == "":
    return None
  if portions <=0:
    return None
  #len checks whether the ingredient list is empty so the funtion can stop before saving a recipe without ingredients.
  if len(ingredient_list) == 0:
    return None
    
  recipe = {
    "name": cleaned_name,
    "portions": portions,
    "ingredients": ingredient_list}
  
  recipes.append(recipe)
  return recipe

#Userstory 2  
def list_recipes(recipes):
  #Return a shallow copy of the saved recipes list
  #Prevents callers from accidentally modifying the original list structure
  copied_recipes = []
  for recipe in recipes:
    copied_recipes.append(recipe)
  return copied_recipes

#Userstory 3
def search_recipes(recipes, query):
  #Return recipes whose name contains the search query (case-insensitive)
  #Return an empty list if the search text is blank.
  cleaned_query = query.strip().lower()
  matches = []
  if cleaned_query == "":
    return matches

  for recipe in recipes:
    recipe_name = recipe["name"].lower()
    if cleaned_query in recipe_name:
      matches.append(recipe)
  return matches
