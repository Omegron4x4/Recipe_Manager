#sebastian main
from recipe_details import classify_recipe, get_recipe_details, scale_recipe
from storage import empty_data, load_data, save_data

#Karolina main
from recipes import add_recipe, search_recipes
from ingredients import INGREDIENTS, UNITS

#Niels main
from ingredients import is_valid_ingredient, is_valid_unit, make_item
from pantry import deduct_pantry
from shopping import (
    add_recipe_to_shopping_list,
    add_shopping_item,
    create_shopping_list,
    delete_shopping_list,
    is_shopping_list_name_taken,
    remove_shopping_item,
    update_shopping_item
)

#Kenan main 
from pantry import add_pantry_item, find_cookable_recipes, remove_pantry_item
from nutrition import calculate_calories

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
            unit = input(f"Unit ({'/'.join(UNITS)}, 911 = main menu): ").strip().lower()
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

#Niels Main
def get_non_empty_text(prompt):
    # keeps asking until the user enters text that is not empty
    while True:
        text = input(prompt).strip()
        if text == BACK_TO_MAIN:
            return None
        if text != "":
            return text
        print("Error: Input cannot be empty.")


def ask_yes_no(prompt):
    # asks a yes/no question and returns True, False, or back to main menu if 911 
    while True:
        answer = input(prompt + " [y/n] (911 = main menu): ").strip().lower()
        if answer == BACK_TO_MAIN:
            return None
        if answer == "y" or answer == "yes":
            return True
        elif answer == "n" or answer == "no" or answer == "":
            return False
        else:
            print("Error: Please enter 'y' or 'n' (or 911 for main menu).")


def format_item(item):
    # converts a dictionary entry to a string
    text = f"{item['name']}: {item['quantity']} {item['unit']}"
    return text


def show_items(items, empty_message="No items."):
    # prints any list with numers
    #checks if the list is empty to start with
    if len(items) == 0:
        print(empty_message)
        return

    number = 1
    for item in items:
        print(f"{number}. {format_item(item)}")
        number = number + 1
    #loops through the list, printing each item 


def choose_recipe(recipes):
    # shows all recipes and returns the one the user picks
    if len(recipes) == 0:
        print("No saved recipes available.")
        return None

    show_recipes(recipes)
    index = choose_from_list(len(recipes), "Recipe number (911 = main menu): ")

    # stop and go back to main menu if the user typed 911
    if index is None:
        return None

    selected_recipe = recipes[index]
    return selected_recipe


def prompt_for_ingredient_item():
    # asks the user for a valid ingredient, unit, and quantity
    print("Available ingredients:")
    for ingredient in INGREDIENTS:
        print(ingredient)

    # 1. ask for a valid ingredient name
    while True:
        name = input("Ingredient name (911 = main menu): ").strip()
        if name == BACK_TO_MAIN:
            return None
        name = name.capitalize()
        if is_valid_ingredient(name):
            break
        else:
            print("Error: Unknown ingredient. Choose from the predefined list.")

    # 2. ask for a valid unit
    while True:
        unit = input("Unit (g/ml) (911 = main menu): ").strip().lower()
        if unit == BACK_TO_MAIN:
            return None
        if is_valid_unit(unit):
            break
        else:
            print("Error: Invalid unit. Use g or ml.")

    # 3. ask for a positive whole number quantity
    quantity = get_positive_int("Quantity (911 = main menu): ")
    if quantity is None:
        return None

    item = make_item(name, quantity, unit)
    return item

#Karolina main
def search_recipes_menu(data):
    query = get_non_empty_text("Search text (911 = main menu): ")
    if query is None:
        return
    matches = search_recipes(data["recipes"], query)
    show_recipes(matches, "No matching recipes.")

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


    #Kenan main 
    # Calculate total and per-portion calories
    calories = calculate_calories(recipe)
    if calories is None:
        print("Calories unavailable: dataset has no calorie value for one or more ingredient units.")
    else:
        per_portion = calories / recipe["portions"]
        print(f"Calories: {calories:.2f} kcal total, {per_portion:.2f} kcal per portion")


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
    print("\nWhich recipe do you want to scale?")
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

# NIELS: Shopping list menus & flows (US6, US8, US9)

def get_unique_shopping_list_name(shopping_lists):
    # makes sure that shopping list name is not already taken
    while True:
        list_name = get_non_empty_text("Shopping list name (911 = main menu): ")
        if list_name is None:
            return None
        if is_shopping_list_name_taken(shopping_lists, list_name):
            print("Error: A shopping list with that name already exists.")
        else:
            return list_name

def add_single_recipe_to_shopping_flow(data, recipe_to_add):
    # lets user add a recipe to an existing shopping list or make a new list
    lists = data["shopping_lists"]

    while True:
        print("\n--- Add Recipe to Shopping List ---")
        print("1. Add to an existing shopping list")
        print("2. Create a new shopping list")
        print("911. Return to main menu")
        choice = input("Choice: ").strip()

        if choice == BACK_TO_MAIN:
            return
        elif choice == "1":
            #no list found
            if len(lists) == 0:
                print("No existing shopping lists found. Please create a new list.")
                continue
            #loops thorugh available lists and prints them
            number = 1
            for current_list in lists:
                print(f"{number}. {current_list['name']}")
                number = number + 1

            list_index = choose_from_list(len(lists), "Shopping list number (911 = main menu): ")
            if list_index is None:
                return

            target_list = lists[list_index]
            add_recipe_to_shopping_list(target_list, recipe_to_add)
            save_data(data)
            print(f"Added '{recipe_to_add['name']}' to '{target_list['name']}'.")
            return
        elif choice == "2":
            list_name = get_unique_shopping_list_name(lists)
            if list_name is None:
                return

            # put the single recipe in a list because create_shopping_list expects a list of recipes
            recipe_list = [recipe_to_add]
            shopping_list = create_shopping_list(recipe_list, list_name)

            # ask if pantry stock should be deducted before saving
            proposed_pantry = data["pantry"]
            deduct_choice = ask_yes_no("Deduct available pantry stock from this shopping list?")
            if deduct_choice is None:
                return
            if deduct_choice == True:
                # deduct_pantry returns two lists: remaining items to buy and updated pantry stock
                remaining_items, proposed_pantry = deduct_pantry(shopping_list["items"], data["pantry"])
                shopping_list["items"] = remaining_items

            print(f"\n--- Preview: {shopping_list['name']} ---")
            show_items(shopping_list["items"], "Nothing to buy (all covered by pantry).")

            save_choice = ask_yes_no("Save this shopping list?")
            if save_choice is None:
                return
            if save_choice == True:
                data["pantry"] = proposed_pantry
                data["shopping_lists"].append(shopping_list)
                save_data(data)
                print("Shopping list saved.")
            else:
                print("Shopping list cancelled.")
            return
        else:
            print("Error: Select 1, 2, or 911 to return to main menu.")


def create_shopping_menu(data):
    # creates a new shopping list with one or more shopping lists
    recipes = data["recipes"]
    if len(recipes) == 0:
        print("Add a recipe first before creating a shopping list.")
        return

    show_recipes(recipes)
    raw_numbers = get_non_empty_text("Recipe numbers separated by commas (e.g. 1,2) (911 = main menu): ")
    if raw_numbers is None:
        return
    parts = raw_numbers.split(",")

    selected_recipes = []
    used_indices = []

    for part in parts:
        cleaned_part = part.strip()
        if cleaned_part == BACK_TO_MAIN:
            return
        try:
            num = int(cleaned_part)
        except ValueError:
            print("Error: Enter valid recipe numbers separated by commas.")
            return

        if num < 1 or num > len(recipes):
            print("Error: Select numbers from the displayed recipe list.")
            return

        index = num - 1
        if index in used_indices:
            print("Error: Please select each recipe only once.")
            return

        used_indices.append(index)
        original = recipes[index]
        prompt_text = f"Portions for '{original['name']}' (default {original['portions']}) (911 = main menu): "
        desired_portions = get_positive_int(prompt_text)
        if desired_portions is None:
            return
        scaled = scale_recipe(original, desired_portions)
        if scaled is not None:
            selected_recipes.append(scaled)

    # makes sure the name is unique
    list_name = get_unique_shopping_list_name(data["shopping_lists"])
    if list_name is None:
        return
    shopping_list = create_shopping_list(selected_recipes, list_name)

    # ask if pantry stock should be deducted
    proposed_pantry = data["pantry"]
    deduct_choice = ask_yes_no("Deduct available pantry stock from this shopping list?")
    if deduct_choice is None:
        return
    if deduct_choice == True:
        # deduct_pantry returns two lists: remaining items to buy and updated pantry stock
        remaining_items, proposed_pantry = deduct_pantry(shopping_list["items"], data["pantry"])
        shopping_list["items"] = remaining_items

    print(f"\n--- Preview: {shopping_list['name']} ---")
    show_items(shopping_list["items"], "Nothing to buy (all covered by pantry).")

    save_choice = ask_yes_no("Save this shopping list?")
    if save_choice is None:
        return
    if save_choice == True:
        data["pantry"] = proposed_pantry
        data["shopping_lists"].append(shopping_list)
        save_data(data)
        print("Shopping list saved.")
    else:
        print("Shopping list cancelled.")


def edit_shopping_menu(data):
    # lets the user view, edit, or delete an existing shopping list
    lists = data["shopping_lists"]
    if len(lists) == 0:
        print("No saved shopping lists.")
        return

    number = 1
    for current_list in lists:
        print(f"{number}. {current_list['name']}")
        number = number + 1

    list_index = choose_from_list(len(lists), "Shopping list number (911 = main menu): ")
    if list_index is None:
        return
    selected_list = lists[list_index]

    print(f"\n--- {selected_list['name']} ---")
    show_items(selected_list["items"], "Nothing to buy.")
    print("1. Add item   2. Remove item   3. Update quantity   4. Add recipe   5. Delete list   911. Main menu")
    action = input("Choice: ").strip()

    if action == BACK_TO_MAIN:
        return
    elif action == "1":
    
        new_item = prompt_for_ingredient_item()
        if new_item is None:
            return
        add_shopping_item(selected_list, new_item["name"], new_item["quantity"], new_item["unit"])
        save_data(data)
        print("Item added and shopping list saved.")
    elif action == "2":
        # remove a chosen item from the list
        if len(selected_list["items"]) == 0:
            print("This list has no items to remove.")
            return
        item_index = choose_from_list(len(selected_list["items"]), "Item number to remove (911 = main menu): ")
        if item_index is None:
            return
        remove_shopping_item(selected_list, item_index)
        save_data(data)
        print("Item removed and shopping list saved.")
    elif action == "3":
        # update the quantity of a chosen item
        if len(selected_list["items"]) == 0:
            print("This list has no items to update.")
            return
        item_index = choose_from_list(len(selected_list["items"]), "Item number to update (911 = main menu): ")
        if item_index is None:
            return
        new_quantity = get_positive_int("New quantity (911 = main menu): ")
        if new_quantity is None:
            return
        update_shopping_item(selected_list, item_index, new_quantity)
        save_data(data)
        print("Quantity updated and shopping list saved.")
    elif action == "4":
        recipe = choose_recipe(data["recipes"])
        if recipe is None:
            return

        scale_choice = ask_yes_no("Do you want to scale this recipe before adding it to the shopping list?")
        if scale_choice is None:
            return
        if scale_choice == True:
            prompt_text = f"Portions for '{recipe['name']}' (default {recipe['portions']}) (911 = main menu): "
            new_portions = get_positive_int(prompt_text)
            if new_portions is None:
                return
            scaled = scale_recipe(recipe, new_portions)
            if scaled is None:
                return
            recipe = scaled

        add_recipe_to_shopping_list(selected_list, recipe)
        save_data(data)
        print(f"Added '{recipe['name']}' ({recipe['portions']} portions) to '{selected_list['name']}'.")
    elif action == "5":
        # ask for confirmation before deleting the whole shopping list
        delete_choice = ask_yes_no(f"Delete '{selected_list['name']}'?")
        if delete_choice is None:
            return
        if delete_choice == True:
            delete_shopping_list(lists, list_index)
            save_data(data)
            print("Shopping list deleted.")
    else:
        print("Error: Invalid option.")



#Kenan main 
def pantry_menu(data):
    # View, add, or remove items in the pantry
    # Prevents removing more quantity than what is currently in stock
    pantry = data["pantry"]
    print("\n--- Current Pantry Stock ---")
    show_items(pantry, "The pantry is empty.")
    print("1. Add stock   2. Remove stock   911. Main menu")
    while True:
        action = input("Choice: ").strip()
        if action in ("1", "2", BACK_TO_MAIN):
            break
        else:
            print("Error: Select a valid option.")

    if action == BACK_TO_MAIN:
        return
    elif action == "1":
        new_item = prompt_for_ingredient_item()
        if new_item is None:
            return
        add_pantry_item(pantry, new_item["name"], new_item["quantity"], new_item["unit"])
        save_data(data)
        print("Pantry updated and saved.")
    elif action == "2":
        if len(pantry) == 0:
            print("The pantry is empty.")
            return
        item_index = choose_from_list(len(pantry), "Item number to remove from (911 = main menu): ")
        if item_index is None:
            return
        target = pantry[item_index]
        qty_to_remove = get_positive_int("Quantity to remove (911 = main menu): ")
        if qty_to_remove is None:
            return
        if remove_pantry_item(pantry, target["name"], qty_to_remove, target["unit"]):
            save_data(data)
            print("Pantry updated and saved.")
        else:
            print("Error: Not enough stock in the pantry.")
    else:
        print("Error: Select a valid option.")


#Kenan main 
def find_cookable_menu(data):
    # Find recipes that can be cooked using current pantry stock
    # Checks scaled ingredient quantities against available pantry items
    if len(data["recipes"]) == 0:
        print("No saved recipes available.")
        return

    desired_portions = get_positive_int("How many portions do you need? (911 = main menu): ")
    if desired_portions is None:
        return

    cookable = find_cookable_recipes(data["recipes"], data["pantry"], desired_portions)
    show_recipes(
        cookable,
        f"No recipes can be cooked for {desired_portions} portions with the current pantry stock.",
    )


#save and load

def storage_menu(data):
    # lets the user manually save or reload application data
    print("1. Save data   2. Load data   911. Main menu")
    action = input("Choice: ").strip()

    if action == BACK_TO_MAIN:
        return
    elif action == "1":
        saved = save_data(data)
        if saved == True:
            print("Data saved successfully.")
    elif action == "2":
        load_choice = ask_yes_no("Load saved data and replace current session?")
        if load_choice is None:
            return
        if load_choice == True:
            loaded = load_data()
            if loaded is not None:
                # update the existing data dictionary so the whole program gets the loaded lists
                data["recipes"] = loaded["recipes"]
                data["pantry"] = loaded["pantry"]
                data["shopping_lists"] = loaded["shopping_lists"]
                print("Data loaded successfully.")
    else:
        print("Error: Select a valid option.")

#Shared main menu
def display_main_menu():
    # Display all available menu options
    print("\n=== Recipe Manager — Group G ===")
    print("(Enter 911 at any prompt to return to the main menu)")
    print("1. Add recipe")
    print("2. Search recipes")
    print("3. View recipe details")
    print("4. Scale recipe")
    print("5. Create shopping list")
    print("6. View / edit shopping lists")
    print("7. Manage pantry")
    print("8. Find recipes I can cook")
    print("9. Save / load data")
    print("0. Exit")
    
#Shared main program
def main():
    # Load saved data when starting the program
    data = load_data()
    if data is None:
        print("Starting with an empty session because saved data could not be loaded.")
        data = empty_data()

    while True:
        display_main_menu()
        choice = input("Choice: ").strip()

        if choice == EXIT_APP:
            save_choice = ask_yes_no("Save all data before exiting?")
            if save_choice is None:
                continue
            if save_choice:
                save_data(data)
                print("Data saved.")
            print("Goodbye!")
            break
        elif choice == BACK_TO_MAIN:
            print("Already at the main menu.")
        elif choice == ADD_RECIPE:
            add_recipe_menu(data)
        elif choice == SEARCH_RECIPES:
            search_recipes_menu(data)
        elif choice == VIEW_DETAILS:
            view_details_menu(data)
        elif choice == SCALE_RECIPE:
            scale_recipe_menu(data)
        elif choice == CREATE_SHOPPING:
            create_shopping_menu(data)
        elif choice == EDIT_SHOPPING:
            edit_shopping_menu(data)
        # Kenan main (US13, US14)
        elif choice == MANAGE_PANTRY:
            pantry_menu(data)
        elif choice == FIND_COOKABLE:
            find_cookable_menu(data)
        elif choice == SAVE_LOAD:
            storage_menu(data)
        else:
            print("Error: Select a valid option from the menu (0-9).")


if __name__ == "__main__":
    main()
