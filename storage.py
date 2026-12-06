
# Use pickle module to serialize (save) and deserialize (load)
import pickle
#load the pre defined pantry and recipes for program testing
from pantry import get_default_pantry
from recipes import get_default_recipes

DEFAULT_DATA_FILE = "data.dat"
#needs to use data from pantry and recipes

#will run if no data file is found when the programs is started up
def empty_data():
    # creates a clean default data structure for the application - with 3 keys- recipes, pantry and shopping list
    # Preloads the predefined recipes and pantry 
    # determines the 3 keys
    return {
        "recipes": get_default_recipes(),
        "pantry": get_default_pantry(),
        "shopping_lists": [],
    }

#define load and save data

def save_data(data, filename=DEFAULT_DATA_FILE):
    # Save recipes, pantry items, and shopping lists to a binary file using pickle
    try:
        with open(filename, "wb") as file:
            # serialize and save
            pickle.dump(data, file)
        return True
    # in case there is a failure
    except OSError:
        print(f"Error: Could not save data to '{filename}'.")
        return False

#Validate ingredient and pantry items
def valid_items(items):
    if type(items) != list:
        return False

    for item in items:
        if type(item) != dict:
            return False
        if type(item.get("name")) != str or not item["name"].strip():
            return False
        if type(item.get("quantity")) != int or item["quantity"] <= 0:
            return False
        if item.get("unit") not in ("g", "ml"):
            return False

    return True


#Validate the complete saved data structure
def valid_data(data):
    if type(data) != dict:
        return False

    for key in ("recipes", "pantry", "shopping_lists"):
        if type(data.get(key)) != list:
            return False

    if not valid_items(data["pantry"]):
        return False

    for recipe in data["recipes"]:
        if type(recipe) != dict:
            return False
        if type(recipe.get("name")) != str or not recipe["name"].strip():
            return False
        if type(recipe.get("portions")) != int or recipe["portions"] <= 0:
            return False
        if not valid_items(recipe.get("ingredients")) or not recipe["ingredients"]:
            return False

    for shopping_list in data["shopping_lists"]:
        if type(shopping_list) != dict:
            return False
        if type(shopping_list.get("name")) != str or not shopping_list["name"].strip():
            return False
        if not valid_items(shopping_list.get("items")):
            return False

    return True


def load_data(filename=DEFAULT_DATA_FILE):
    # Load app data file using pickle, or return None if corrupted
    # Returns empty_data() on first run when the save file does not exist
    # return None stops function and tells main that file is broken
    try:
        with open(filename, "rb") as file:
            loaded = pickle.load(file)

        #Validate the complete loaded data structure
        if not valid_data(loaded):
            print(f"Error: Data file '{filename}' contains invalid or corrupted data.")
            return None

        # Return data only if validation is successful
        return loaded
    
#exception handlers:
    except FileNotFoundError:
 # first time you run the program to load the starter data
        starter_data = empty_data()
        save_data(starter_data, filename)
        return starter_data
    except OSError:
        print(f"Error: Could not load data from '{filename}'.")
        return None
    except (EOFError, pickle.UnpicklingError, ValueError, ImportError, AttributeError):
        print(f"Error: Data file '{filename}' is empty or corrupted.")
        return None

