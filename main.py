import sys
from stats import get_num_words, get_character_count, sort_stats

def get_book_text(file_path: str):
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()

def main():
    
    if len(sys.argv) != 2:
        print('Usage: python3 main.py <path_to_book>')
        exit(1)

    file_path = sys.argv[1]
    file_content = get_book_text(file_path)

    print('============ BOOKBOT ============')
    print('Analyzing book found at books/frankenstein.txt...')
    print('----------- Word Count ----------')
    print(f'Found {get_num_words(file_content)} total words')
    print('--------- Character Count -------')

    character_count = get_character_count(file_content)

    for item in sort_stats(character_count):
        if item['char'].isalpha():
            print(f'{item["char"]}: {item["num"]}')
    

main()