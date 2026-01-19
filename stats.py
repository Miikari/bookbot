def get_book_text(filepath):
    with open(filepath) as f:
        # do something with f (the file) here
        file_contents = f.read()
    return file_contents

def get_num_words(filepath):
    list = get_book_text(filepath).split()
    count = len(list)
    return count

def get_chars_dict(book):
    text = get_book_text(book)
    d = dict()
    for character in text:
        c = character.lower()
        if c not in d:
            d[c] = 1
        else:
            d[c] += 1
    return d   

def chars_dict_to_sorted_list(dicti):
    result = []
    for key, value in dicti.items():
        dictionary = dict()
        dictionary["char"] = key
        dictionary["num"] = value
        result.append(dictionary)
    
    result.sort(key=sort_on, reverse=True)
    return result



# A function that takes a dictionary and returns the value of the "num" key
# This is how the `.sort()` method knows how to sort the list of dictionaries
def sort_on(items):
    return items["num"]

# [{'name': 'plane', 'num': 10}, {'name': 'car', 'num': 7}, {'name': 'boat', 'num': 2}]