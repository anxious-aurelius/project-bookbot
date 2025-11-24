def get_num_words(content: str):
    content_list = content.split(sep=' ')
    return len(content_list)

def get_character_count(content: str):
    char_stats = {}
    for c in content:
        char_stats[c.lower()] = char_stats.get(c.lower(),0) + 1

    return char_stats


def sort_stats(char_stats: dict):

    temp_list = []
    for key, value in char_stats.items():
        temp_dict = {}
        temp_dict['char'] = key
        temp_dict['num'] = value
        temp_list.append(temp_dict)

    temp_list.sort(reverse=True, key= lambda item: item['num'])

    return temp_list
    

