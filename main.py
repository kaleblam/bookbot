import sys
from stats import count_words
from stats import count_character
from stats import dict_sort

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_string = f.read()
    return file_string

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    
    if len(sys.argv) == 2:
        book_path = sys.argv[1]


    
    #book_path = "books/frankenstein.txt"
    text = get_book_text(book_path)
    count = count_words(text)   # type int
    char_count = count_character(text) #type dictionary
    sorted_chars = dict_sort(char_count) # type list
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {count} total words")
    print("--------- Character Count -------")
    for item in sorted_chars:
        if item["char"].isalpha():
            print(f"{item['char']}: {item['num']}")
    print("============= END ===============")
        

   # print(f"Found {count} total words")
    #print(char_count)
    #print(sorted)

main()