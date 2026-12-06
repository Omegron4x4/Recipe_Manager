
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


def load_data(filename=DEFAULT_DATA_FILE):
    # Load app data file using pickle, or return None if corrupted
    # Returns empty_data() on first run when the save file does not exist
    # return None stops function and tells main that file is broken
    try:
        with open(filename, "rb") as file:
            loaded = pickle.load(file)

        # checks that the file has the keys recipes, pantry and shopping_lists
        if type(loaded) != dict or "recipes" not in loaded or "pantry" not in loaded or "shopping_lists" not in loaded:
            print(f"Error: Data file '{filename}' is missing required sections.")
            return None

        # runs if the check is passed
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
    except (EOFError, pickle.UnpicklingError, ValueError):
        print(f"Error: Data file '{filename}' is empty or corrupted.")
        return None

