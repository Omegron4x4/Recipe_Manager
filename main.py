#sebastian main
from recipe_details import classify_recipe, get_recipe_details, scale_recipe
from storage import empty_data, load_data, save_data

#Karolina main
from recipes import add_recipe
from ingredients import INGREDIENTS, UNITS

# Menu option constants
ADD_RECIPE = "1"
SEARCH_RECIPES = "2"
VIEW_DETAILS = "3"
SCALE_RECIPE = "4"
CREATE_SHOPPING = "5"
EDIT_SHOPPING = "6"
MANAGE_PANTRY = "7"
FIND_COOKABLE = "8"
SAVE_LOAD = "9"
EXIT_APP = "0"

#Escape Code: typing "911" at any prompt returns None up the call chain
BACK_TO_MAIN = "911"

#Karolina main
def add_recipe_menu(data):
    name = input("Recipe name (911 = main  menu): ").strip()
    if name == BACK_TO_MAIN:
        return
    if not name:
        print("Error: Recipe name cannot be empty.")
        return
        
    portions = get_positive_int("Portions (911 = main menu): ")
    if portions is None:
        return
        
    items = []
    print("Available ingredients:")
    for ingredient in INGREDIENTS:
        print(ingredient)
        
    while True:
        ingredient_name = input("Ingredient (Enter to finish, 911 = main menu): ").strip()
        if ingredient_name == BACK_TO_MAIN:
            return
            
        if ingredient_name == "":
            if len(items) == 0:
                print("Error: Add at least one ingredient.")
                continue
            break
            
        ingredient_name = ingredient_name.capitalize()
        if ingredient_name not in INGREDIENTS:
            print("Error: Choose an ingredient from the list.")
            continue
        
        while True:
            unit = input("Unit (911 = main menu): ").strip().lower()
            if unit == BACK_TO_MAIN:
                return
            if unit in UNITS:
                break
            print("Error: Choose a valid unit.")

        quantity = get_positive_int("Quantity (911 = main menu): ")
        if quantity is None:
            return
    
        items.append({
            "name": ingredient_name,
            "quantity": quantity,
            "unit": unit
        })

    add_recipe(data["recipes"], name, portions, items)
    if save_data(data):
        print("Recipe added and saved.")

#Karolina main
def get_positive_int(prompt):
    while True:
        raw = input(prompt).strip()
        if raw == BACK_TO_MAIN:
            return None
        try:
            value = int(raw)
            if value > 0:
                return value
            print("Error: Number must be greater than 0.")
        except ValueError:
            print("Error: Please enter a valid whole number.")

def show_recipes(recipes, empty_message="No saved recipes."):
    if len(recipes) == 0:
        print(empty_message)
        return

    number = 1
    for recipe in recipes:
        print(f"{number}. {recipe['name']} ({recipe['portions']} portions)")
        number = number + 1

def choose_from_list(max_count, prompt):
    while True:
        number = get_positive_int(prompt)
        if number is None:
            return None
        if number <= max_count:
            return number - 1
        print(f"Error: Choose a number from 1 to {max_count}.")

#sebastian main
def show_details(recipe, pantry):
    # Display ingredients, pantry availability, dietary status, and calories (US4, US10, US12)
    # Checks recipe is not None before reading dictionary keys
    if recipe is None:
        return

    print(f"\n--- {recipe['name']} ({recipe['portions']} portions) ---")
    details = get_recipe_details(recipe, pantry)

    if len(details) == 0:
        print("No ingredient quantities remain after rounding.")
        return

    for item in details:
        print(f"- {format_item(item)} | In pantry: {item['available']} {item['unit']}")

    # Check Vegan / Vegetarian / Neither status
    diet_status = classify_recipe(recipe)
    print(f"Diet: {diet_status}")




#sebastian main
def view_details_menu(data):
    # View recipe details, then offer to add to a shopping list or scale it (US4, US5)
    # After scaling, asks whether to add the scaled recipe to a shopping list
    recipe = choose_recipe(data["recipes"])
    if recipe is None:
        return

    show_details(recipe, data["pantry"])

    # Ask if the user wants to add the unscaled recipe to a shopping list
    add_choice = ask_yes_no("Do you want to add this recipe to a shopping list?")
    if add_choice is None:
        return
    if add_choice:
        add_single_recipe_to_shopping_flow(data, recipe)

    # Ask if the user wants to scale this recipe
    scale_choice = ask_yes_no("Do you want to scale this recipe?")
    if scale_choice is None or not scale_choice:
        return

    new_portions = get_positive_int("New number of portions (911 = main menu): ")
    if new_portions is None:
        return

    scaled = scale_recipe(recipe, new_portions)
    if scaled is None:
        return

    show_details(scaled, data["pantry"])

    # After scaling, ask if the user wants to add the scaled recipe to a shopping list
    add_scaled_choice = ask_yes_no("Do you want to add this scaled recipe to a shopping list?")
    if add_scaled_choice is None:
        return
    if add_scaled_choice:
        add_single_recipe_to_shopping_flow(data, scaled)



#sebastian main
def scale_recipe_menu(data):
    # Scale a chosen recipe to a new portion count and ask to add to a shopping list (US5)
    recipe = choose_recipe(data["recipes"])
    if recipe is None:
        return

    new_portions = get_positive_int("New number of portions (911 = main menu): ")
    if new_portions is None:
        return

    scaled = scale_recipe(recipe, new_portions)
    if scaled is None:
        return

    show_details(scaled, data["pantry"])

    # After scaling, ask if the user wants to add the scaled recipe to a shopping list
    add_choice = ask_yes_no("Do you want to add this scaled recipe to a shopping list?")
    if add_choice is None:
        return
    if add_choice:
        add_single_recipe_to_shopping_flow(data, scaled)



#sebastian main US story 11 teamwork
