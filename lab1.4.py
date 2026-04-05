def sort_words_by_length():
    text = input("Введите текст: ")
    words = text.split()
    long_words = [word for word in words if len(word) > 7]
    medium_words = [word for word in words if 4 <= len(word) <= 7]
    short_words = [word for word in words if len(word) < 4]
    sorted_words = long_words + medium_words + short_words
    print(" ".join(sorted_words))

if __name__ == "__main__":
    sort_words_by_length()
