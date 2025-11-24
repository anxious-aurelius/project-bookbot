def get_book_text(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()


def main():
    file_path = './books/frankenstein.txt'
    file_content = get_book_text(file_path)
    print(file_content)


main()