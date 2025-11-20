def count_words(string):
    words = string.split()
    return len(words)

def count_character(text):
    char_count = dict()
    for char in text.lower():
        if char in char_count:
          char_count[char] += 1

        else:
            char_count[char] = 1

    return char_count

def sort_on(items):
    return items["num"]

def dict_sort(dict):
    sorted = []
    for key in dict:
        value = dict[key]
        sorted.append({"char": key, "num": value})

    sorted.sort(reverse=True, key=sort_on)
    return sorted