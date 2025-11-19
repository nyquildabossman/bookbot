import sys
from stats import get_word_count, count_of_character, sorted_character_count




def get_book_text(path_to_file):
    with open(path_to_file, encoding='utf-8') as f:
        file_content = f.read()
    return file_content


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    path_to_file = sys.argv[1]
    result = get_book_text(path_to_file)
    count = get_word_count(result)
    chr_count = count_of_character(result)
    sorted_chr_count = sorted_character_count(result)
    print(f'============ BOOKBOT ============\n\nAnalyzing book found at books/frankenstein.txt...\n\n---------- Word Count ----------\n\n')
    print(f'Found {count} total words\n\n')
    print(f'--------- Character Count -------\n\n')
    for char, num in sorted_chr_count.items():
        print(f'{char}: {num}\n')
    print(f'============= END ===============')
   

main()
    