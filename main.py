from stats import get_chars, get_num_words, get_sorted_chars
import sys

def get_book_text(path_to_file):    
    with open(path_to_file) as f:        
        file_contents = f.read()
        return file_contents

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    print("============ BOOKBOT ============")
    path_to_book = sys.argv[1]
    print(f"Analyzing book found at {path_to_book}...")
    content = get_book_text(path_to_book)

    print("----------- Word Count ----------")
    word_count = get_num_words(content)
    print(f"Found {word_count} total words")

    chars = get_chars(content)
    sorted_chars = get_sorted_chars(chars)
    for item in sorted_chars:
        if not item["char"].isalpha():
            continue
        print(f"{item["char"]}: {item["num"]}")
    print("============= END ===============")
main()

