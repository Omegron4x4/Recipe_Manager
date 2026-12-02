# pantry.py
# Kenan (US7, US13, US14)

from ingredients import INGREDIENTS, combine_items, make_item
from recipe_details import scale_recipe


def add_pantry_item(pantry, name, quantity, unit):
    # Add a positive quantity of an ingredient to the pantry and merge duplicates
    # Rebuilds the pantry list in place after combining matching items
    if quantity <= 0:
        return False

    new_item = make_item(name, quantity, unit)
    pantry.append(new_item)

    merged_pantry = combine_items(pantry)
    pantry.clear()
    for item in merged_pantry:
        pantry.append(item)

    return True


def remove_pantry_item(pantry, name, quantity, unit):
    # Remove a quantity from a matching pantry item if enough stock is available
    # Returns False if the item does not exist or quantity exceeds available stock
    if quantity <= 0:
        return False

    cleaned_name = name.strip().capitalize()
    cleaned_unit = unit.strip().lower()

    for item in pantry:
        if item["name"] == cleaned_name and item["unit"] == cleaned_unit:
            if quantity > item["quantity"]:
                return False

            item["quantity"] = item["quantity"] - quantity
            # Remove the item from the pantry once stock reaches zero
            if item["quantity"] <= 0:
                pantry.remove(item)
            return True

    return False


def deduct_pantry(shopping_items, pantry):
    # Subtract matching pantry stock from shopping items and return (to_buy, updated_pantry)
    # Works on a copied pantry list so callers decide whether to keep the deduction
    # Copy pantry items first so the original pantry list is not changed unexpectedly
    updated_pantry = []
    for p_item in pantry:
        copied_p = {
            "name": p_item["name"],
            "quantity": p_item["quantity"],
            "unit": p_item["unit"],
        }
        updated_pantry.append(copied_p)

    to_buy = []
    merged_shopping = combine_items(shopping_items)

    for s_item in merged_shopping:
        needed = s_item["quantity"]

        for p_item in updated_pantry:
            if p_item["name"] == s_item["name"] and p_item["unit"] == s_item["unit"]:
                if p_item["quantity"] >= needed:
                    p_item["quantity"] = p_item["quantity"] - needed
                    needed = 0
                else:
                    needed = needed - p_item["quantity"]
                    p_item["quantity"] = 0

        if needed > 0:
            buy_entry = {
                "name": s_item["name"],
                "quantity": needed,
                "unit": s_item["unit"],
            }
            to_buy.append(buy_entry)

    # Keep only pantry items that still have stock remaining
    final_pantry = []
    for p_item in updated_pantry:
        if p_item["quantity"] > 0:
            final_pantry.append(p_item)

    return to_buy, final_pantry


def find_cookable_recipes(recipes, pantry, desired_portions):
    # Return scaled recipes that can be fully cooked with current pantry stock
    # Uses deduct_pantry to check if zero ingredients are missing
    cookable = []

    for recipe in recipes:
        scaled = scale_recipe(recipe, desired_portions)
        # Skip if scaling failed (for example, invalid portions)
        if scaled is None:
            continue

        missing_items, remaining_pantry = deduct_pantry(scaled["ingredients"], pantry)
        if len(missing_items) == 0 and len(scaled["ingredients"]) > 0:
            cookable.append(scaled)

    return cookable

#added by Niels - get_default_pantry - naming for the storage file

def get_default_pantry():
    # add enough ingredients to cook 2 portions Rosti and Cheese Fondue for program testing
    #create an empty list
    default_pantry = []

    # Rosti 2 portions
    add_pantry_item(default_pantry, "Potato", 500, "g")
    add_pantry_item(default_pantry, "Rapeseed oil", 30, "ml")
    add_pantry_item(default_pantry, "Onion", 80, "g")
    add_pantry_item(default_pantry, "Salt", 5, "g")

    # Fondue (2 portions)
    add_pantry_item(default_pantry, "Gruyere", 200, "g")
    add_pantry_item(default_pantry, "Emmental", 200, "g")
    add_pantry_item(default_pantry, "White wine", 150, "ml")
    add_pantry_item(default_pantry, "Bread", 300, "g")
    add_pantry_item(default_pantry, "Garlic", 5, "g")

    return default_pantry