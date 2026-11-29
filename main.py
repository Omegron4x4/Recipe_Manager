#sebastian main
from recipe_details import classify_recipe, get_recipe_details, scale_recipe
from storage import empty_data, load_data, save_data

# Menu option constants
VIEW_DETAILS = "3"
SCALE_RECIPE = "4"
SAVE_LOAD = "9"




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