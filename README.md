# 🍲 Recipe Manager — Group G

A Python console application to store recipes, scale portions, create shopping lists, manage pantry inventory, and view nutritional and dietary information.

## 📑 Table of Contents

- [Project Overview](#project-overview)
- [Problem and Motivation](#problem-and-motivation)
- [User Role](#user-role)
- [Console Interaction](#user-role)
- [Features](#features)
- [User Stories and Acceptance Criteria](#user-stories-and-acceptance-criteria)
- [Ingredient Dataset](#ingredient-dataset)
- [Unit and Scaling Rules](#unit-and-scaling-rules)
- [Responsibilities](#responsibilities)
- [Project Requirements Verification (Console Input, Data Validation, File Processing)](#project-requirements-verification)
- [Note on AI Assistance](#-note-on-ai-assistance)

## Project Overview

The Recipe Manager is a menu-driven Python console application that helps users organize recipes, plan shopping, and keep track of ingredients at home.

## Problem and Motivation

Problem: Home cooks frequently rely on scattered notes, miscalculate ingredient quantities when adjusting servings, buy duplicate items already stored at home, and lack clear visibility into meal calories or vegetarian/vegan suitability. 

Scenario: Before cooking or grocery shopping, a user launches the console application, adds or searches recipes, scales portions to the desired yield, checks available pantry stock, generates a deduplicated shopping list, and saves all application data to disk for future sessions.

## User Role

User Role: Home Cook (User) — Manages personal recipes, scales serving sizes, maintains pantry inventory, builds and edits shopping lists, and checks nutritional/dietary details.

Console Interaction: Users interact via numbered menu options (`0–9`, i.e., `1–9` and `0` to exit). Surrounding whitespace is trimmed and text commands are handled case-insensitively. Invalid menu entries display a clear warning message and re-prompt without terminating the program.

1. Add recipe
2. Search recipes
3. View recipe details
4. Scale recipe
5. Create shopping list
6. View / edit shopping lists
7. Manage pantry
8. Find recipes I can cook
9. Save / Load data
0. Exit

## Features

| Area | Features |
| --- | --- |
| Recipes | Add recipes using predefined ingredients, list saved recipes, search case-insensitively, view details with pantry comparison, and scale portions proportionally. |
| Shopping lists | Create uniquely named lists across multiple recipes, merge identical ingredients sharing the same unit, deduct pantry stock, and add/update/remove items. |
| Pantry | Track home ingredient stock, add/remove quantities with validation, and filter recipes cookable solely from current pantry inventory. |
| Cooking | Identify recipes whose full ingredient requirements (name, unit, and quantity) are met by current pantry stock. |
| Nutrition | Calculate total and per-portion kcal from the predefined ingredient dataset with warnings for unknown ingredients or non-gram units. |
| Dietary information | Classify recipes as Vegan, Vegetarian, or Neither based on the predefined dataset. |
| Data storage | Save and load recipes, shopping lists, and pantry data across sessions. |


## User Stories and Acceptance Criteria

### US1 — Add Recipe

**Responsible:** Karolina

**User story:**  
As a user, I want to add a recipe with its name, predefined ingredients, positive quantities, units and portion yield, so that I can store and reuse it later.

**Acceptance criteria:**

- Given valid inputs (non-empty recipe name, integer portion yield ≥ 1, ingredients from the predefined dataset, and numeric quantity > 0), when saved, the recipe is added to the recipe collection.
- Given an ingredient not in the predefined dataset, when entered, a warning message is displayed and the user is re-prompted without crashing.
- After saving, the recipe is listed under "View recipes" with its name and portion yield.
- Given an empty name, portion yield ≤ 0, non-integer yield, or quantity ≤ 0, an error message is shown and no invalid recipe is saved.
- Only whole numbers are accepted, decimals trigger an error message.

### US2 — View Recipes

**Responsible:** Karolina

**User story:**  
As a user, I want to view a numbered list of all saved recipes with their portion yields, so that I can see what recipes are available.

**Acceptance criteria:**

- Given one or more saved recipes, when "View recipes" is selected, each recipe is shown on its own numbered line (starting at 1) with name and portion yield.
- Given zero saved recipes, when "View recipes" is selected, an informative empty-list message is displayed without crashing.

### US3 — Search Recipes

**Responsible:** Karolina

**User story:**  
As a user, I want to search for saved recipes by full or partial name regardless of capitalization, so that I can quickly locate a specific dish.

**Acceptance criteria:**

- Partial matches are displayed.
- The search is case-insensitive.
- If no recipes match the search term, the user receives a message.

### US4 — View Recipe Details

**Responsible:** Sebastian

**User story:**  
As a user, I want to view a recipe's ingredients, quantities, units, portion yield, available pantry quantities, and dietary status, so that I know which items are already at home, how much is in stock, and whether the dish fits dietary needs.

**Acceptance criteria:**

- Given a valid recipe selection, when details are viewed (`show_details` / `get_recipe_details`), the output shows the recipe name, portion yield, and each merged ingredient (`combine_items`) with its required quantity and unit.
- Comparing each merged ingredient (matching `name` and `unit`) against pantry stock sums matching pantry quantities (`+=`), displays `In pantry: <available> <unit>` alongside each item, defaults to `0` when not in stock, and displays `Diet: <status>` below the items without crashing on invalid selections or empty lists.

### US5 — Scale Recipe

**Responsible:** Sebastian

**User story:**  
As a user, I want to enter a target number of portions so that all ingredient quantities scale proportionally according to a consistent rounding rule.

**Acceptance criteria:**

- Using `new_quantity = int(round(old_quantity * (new_portions / old_portions)))` without automatic unit conversion (e.g., 2 portions with 500 g Potato scaled to 3 portions gives 750 g Potato).
- Scaled quantities are rounded to whole numbers and returned in a new recipe dictionary without mutating the original recipe (items that round to `0` are omitted).
- Given `0`, a negative number, a decimal, or non-numeric text, an error message is shown and the user is re-prompted without a traceback.


### US6 — Create Shopping List

**Responsible:** Niels

**User story:**  
As a user, I want to create a shopping list for one or multiple recipes so that I know which ingredients I need to buy.

**Acceptance criteria:**

- Given one or more valid recipe selections, all ingredients from those recipes are collected into the list.
- Ingredient quantities across selected recipes are accumulated accurately.
- Given a unique, non-empty list name, the shopping list is stored in application state; duplicate names trigger an error message.

### US7 — Exclude Pantry Items from Shopping List

**Responsible:** Kenan

**User story:**  
As a user, I want the option to deduct pantry quantities from my shopping list so that I do not buy too much or purchase duplicate items.

**Acceptance criteria:**

- Pantry quantities can be deducted from the shopping list.
- Items fully covered by pantry stock are removed from the shopping list.
- Items partially covered by pantry stock have their quantities adjusted correctly.
- Items whose stock reaches zero are removed from the pantry.

### US8 — Combine Ingredients

**Responsible:** Niels

**User story:**  
As a user, I want duplicate ingredients across multiple recipes to be merged automatically when they share the same unit, so that my shopping list stays concise.

**Acceptance criteria:**

- Identical ingredients with the same unit are merged, given they have the same unit
- Their quantities are summed correctly.

### US9 — Edit Shopping List for Recipes

**Responsible:** Niels

**User story:**  
As a user, I want to add, update, or remove items in a uniquely named shopping list, so that I can customize my shopping plan before buying.

**Acceptance criteria:**

- Items can be added, removed, or updated.
- Quantities ≤ 0, non-numeric values, or unknown item selections display an error message and leave the list unchanged.
- Each shopping list must have a unique, non-empty name; duplicate names are rejected with an error message

### US10 — View Calories

**Responsible:** Kenan

**User story:**  
As a user, I want to see how many calories are in a dish so that I know how much I am consuming.

**Acceptance criteria:**

- Calories are calculated using the predefined ingredient dataset.

### US11 — Save and Load Data

**Responsible:** All team members — shared responsibility

**User story:**  
As a user, I want all recipes, shopping lists, and pantry inventory to be persisted to structured files and restored upon loading, so that no data is lost between sessions.

**Acceptance criteria:**

- Saving (`save_data`) writes recipes, pantry items, and shopping lists to `data.dat` using `pickle`, returns `True` on success, and displays an error message without crashing if saving fails.
- Loading (`load_data`) restores valid saved data. If no data file exists, starter data is initialized and saved. Loading through `storage_menu` updates the current session data in place.
- Unreadable, empty, corrupted, or structurally invalid data files display an error message without an unhandled Python traceback. The saved data is validated, including required sections, data types, recipe structures, ingredient quantities, units, and shopping list structures. Invalid data is rejected without replacing the current session data.

### US12 — Determine Vegetarian or Vegan Status

**Responsible:** Sebastian

**User story:**  
As a user, I want to see a recipe's dietary classification (`Vegan`, `Vegetarian`, or `Neither vegetarian nor vegan`) when viewing or scaling a recipe based on the predefined ingredient dataset, so that I can check whether a dish fits dietary restrictions.

**Acceptance criteria:**

- **Dietary classification logic (`classify_recipe` in `recipe_details.py`):**
  - If all ingredients have `"vegan": True` → returns `"Vegan"`.
  - If all ingredients have `"vegetarian": True` and at least one has `"vegan": False` → returns `"Vegetarian"`.
  - If any ingredient has `"vegetarian": False` → returns `"Neither vegetarian nor vegan"`.
  - If any ingredient is missing from `INGREDIENTS` → returns `"Unknown (missing dietary data for <name>)"` without crashing.
- **User interface display (`show_details` in `main.py`):**
  - When viewing a recipe's details (Option `3`) or scaling a recipe (Option `4`), the dietary status is displayed directly below the ingredient list as `Diet: <status>`.

### US13 — Manage Pantry

**Responsible:** Kenan

**User story:**  
As a user, I want to add and remove pantry items so that I can see what I have at home.

**Acceptance criteria:**

- Quantities are stored correctly.
- Removing more than the available quantity triggers an error message.

### US14 — Cook Recipes Without Shopping

**Responsible:** Kenan

**User story:**  
As a user, I want to find recipes I can cook using my pantry stock so that I can start cooking without going shopping.

**Acceptance criteria:**

- Recipes are shown only if all required ingredients are available in sufficient quantities.
- Recipes with missing ingredients or insufficient quantities are excluded.

## Ingredient Dataset

| Ingredient | kcal per 100 g | Vegan | Vegetarian |
| --- | ---: | :---: | :---: |
| Sugar | 400 | Yes | Yes |
| Milk | 60 | No | Yes |
| Egg | 155 | No | Yes |
| Butter | 720 | No | Yes |
| Tomato | 18 | Yes | Yes |

## Unit and Scaling Rules

### Units

- Units are never converted automatically (e.g., `g` stays `g`, `ml` stays `ml`); merging, comparison, and deduction require matching ingredient name and unit.

### Scaling Formula
```python
Scaling Formula: new_quantity = int(round(old_quantity * (new_portions / old_portions))) with whole-number rounding and validation rejecting portions ≤ 0, decimals, or non-numeric inputs.
```

## Responsibilities

| Team member | User stories | Main areas |
| --- | --- | --- |
| Karolina | US1, US2, US3 | Add, view, and search recipes |
| Sebastian | US4, US5, US12 | Recipe details, scaling, and dietary classification |
| Niels | US6, US8, US9 | Shopping list creation, combining ingredients, and editing |
| Kenan | US7, US10, US13, US14 | Pantry management, pantry deductions, calories, and available recipes |
| All team members | US11 | Saving and loading data |


## Project Requirements Verification

- **Console Input:** The application runs as an interactive menu-driven console program (`0–9`) where users browse, search, scale, and inspect recipes, manage pantry stock, build/edit shopping lists, and save or load session data.
- **Data Validation:** User inputs are validated before processing—rejecting invalid menu choices, empty names, non-positive or non-integer portion/quantity values where required, and unknown ingredients—with clear error/warning messages and no unhandled tracebacks.
- **File Processing:** Application data (`recipes`, `pantry`, and `shopping_lists`) is persisted to and loaded from disk (`data.dat`), initializing default/empty data when no file exists yet and handling missing or corrupted files safely without crashing.

## 🤖 Note on AI Assistance

AI tools, including ChatGPT, were used during this project
as learning and support tools, specifically for:

- Brainstorming ideas and exploring possible solutions.
- Suggesting code implementations and error-handling approaches.
- Supporting debugging and testing.
- Explaining programming concepts and code functionality.
- Drafting and refining documentation, including the README.md.

The team members remain responsible for the implementation,
review, testing, and understanding of their respective
contributions. AI-generated suggestions were critically
evaluated and adapted to the project's requirements.