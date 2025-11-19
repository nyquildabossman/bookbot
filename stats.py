def get_word_count(file_content):
    words = file_content.split()
    return len(words)

def count_of_character(file_content):
    char_count = {chr(i): 0 for i in range(ord('a'), ord('z') + 1)}
    
    for char in file_content:
        if char.isalpha():
            lower_char = char.lower()
            if 'a' <= lower_char <= 'z':
                char_count[lower_char] += 1
    
    return char_count

def sorted_character_count(file_content):
    char_count = count_of_character(file_content)
    sorted_count = dict(sorted(char_count.items(), key=lambda item: item[1], reverse=True))
    return sorted_count