from stats import get_num_words, get_character_count

def get_book_text(file_path: str):
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()

def main():
    file_path = './books/frankenstein.txt'
    file_content = get_book_text(file_path)
    print(f'Found {get_num_words(file_content)} total words')
    print(get_character_count(file_content))

main()