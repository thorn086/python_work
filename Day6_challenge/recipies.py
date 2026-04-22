import os

from os import system

from pathlib import Path

my_path = Path(Path.home(), 'Recipes')

def countRecipes(path):
    counter = 0
    for txt in Path(path).glob('**/*.txt'):
        counter += 1
    return counter

def start():
    system('clear')
    print('*' * 50)
    print(' '* 2 + '*' * 5 + ' Welcom to the Recipe Administrator ' + '*' * 5)
    print('*' * 50)
    print('\n')
    print(f'The recipes are in locaiton {my_path}')
    print(f'Total recipes: {countRecipes(my_path)}')

    menu_choice = 'x'
    while not menu_choice.isnumeric() or int(menu_choice) not in range(1, 7):
        print('Choose and Option: ')
        print('''
        [1] - Read Recipe
        [2] - Create New Recipe
        [3] - Create New Category
        [4] - Eliminate Recipe
        [5] - Eliminate Category
        [6] - End Program
        ''')
        menu_choice = input('What is your choice? ')
    return int(menu_choice)

def show_categories(path):
    print('Categories: ')
    categories_path = Path(path)
    categories_list = []
    counter = 1

    for folder in categories_path.iterdir():
        folder_str = str(folder.name)
        print(f'[{counter}] - {folder_str}')
        categories_list.append(folder_str)
        counter += 1

    return categories_list

def choose_category(a_list):
    current_choice = 'x'
    while not current_choice.isnumeric() or int(current_choice) not in range(1, len(a_list) + 1):
        current_choice = input('\nChoose a category: ')

    return a_list[int(current_choice) - 1]

def show_recipes(path):
    print('These are the recipes: ')
    recipes_path = Path(path)
    recipes_list = []
    counter = 1
    for recipe in recipes_path.glob('*.txt'):
        recipe_str = str(recipe.name)
        print(f'[{counter}] - {recipe_str}')
        recipes_list.append(recipe)
        counter += 1
        return recipes_list

def choose_recipes(a_list):
    current_recipe = 'x'
    while not current_recipe.isnumeric() or int(current_recipe) not in range(1, len(a_list) + 1):
        current_recipe = input('\nChoose a recipe: ')
    return a_list[int(current_recipe) - 1]

def read_recipes(recipe):
    print(recipe.read_text())

def create_recipe(path):
    print('my path', path)
    exist = False
    while not exist:
        print('Write the name of your recipe: ')
        recipe_name = input() + '.txt'
        print('Write your new recipe ')
        recipe_content = input()
        new_path = Path(path, recipe_name)
        
        if not new_path.exists():
            new_path.write_text(recipe_content)
            print(f'New recipe {recipe_name} created')
            exist = True
        else:
            print(f'Recipe {recipe_name} already exists')

def create_category(path):
    exist = False
    while not exist:
        print('Write the name of your recipe: ')
        category_name = input()
        new_path = Path(path, category_name)

        if not os.path.exists(new_path):
            Path.mkdir(new_path)
            print(f'New category {category_name} created')
            exist = True
        else:
            print(f'Category {category_name} already exists')

def delete_recipes(recipe):
    Path(recipe).unlink()
    print(f'Recipe {recipe} deleted')

def delete_category(category):
    Path(category).unlink()
    print(f'Category {category} deleted')

def return_to_beginning():
    return_choice = 'x'
    while return_choice.lower() != 'b':
        return_choice = input('\n Press "b" to return to the beginning of the program: ')

finish_program = False

while not finish_program:
    menu = start()

    if menu == 1:
        my_categories = show_categories(my_path)
        my_category = choose_category(my_categories)
        category_path = Path(my_path, my_category)
        my_recipes = show_recipes(category_path)
        my_recipe = choose_recipes(my_recipes)
        read_recipes(my_recipe)
        return_to_beginning()
    elif menu == 2:
        my_categories = show_categories(my_path)
        my_category = choose_category(my_categories)
        category_path = Path(my_path, my_category)
        create_recipe(category_path)
        return_to_beginning()
    elif menu == 3:
        create_recipe(my_path)
        return_to_beginning()
    elif menu == 4:
        my_categories = show_categories(my_path)
        my_category = choose_category(my_categories)
        my_recipes = show_categories(my_category)
        my_recipe = choose_recipes(my_recipes)
        delete_recipes(my_recipe)
        return_to_beginning()
    elif menu == 5:
        my_categories = show_categories(my_path)
        my_category = choose_category(my_categories)
        delete_category(my_category)
        return_to_beginning()
    elif menu == 6:
        finish_program = True
