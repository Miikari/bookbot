from stats import get_num_words, get_chars_dict, chars_dict_to_sorted_list
import sys

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
        
    dicti = get_chars_dict(sys.argv[1])
    print(f"Found {get_num_words(sys.argv[1])} total words")
    char_list = chars_dict_to_sorted_list(dicti)
    for char in char_list:
        ch = char["char"]
        if not ch.isalpha():
            continue
        print(f"{ch}: {char["num"]}")


main()