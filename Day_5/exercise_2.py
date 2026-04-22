def unique_letters(string):
    unique_letters = set()

    for letter in string:
        unique_letters.add(letter)
    print(unique_letters)
    list_of_unique_letters = list(unique_letters)
    list_of_unique_letters.sort()
    return list_of_unique_letters

print(unique_letters("Characteristics"))

