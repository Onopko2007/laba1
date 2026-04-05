def capitalize_uppercase_words():
    text = input("Введите текст: ")
    words = text.split()
    result = []
    for word in words:
        if word[0].isupper():
            result.append(word.upper())
        else:
            result.append(word)
    print(" ".join(result))
if __name__ == "__main__":
    capitalize_uppercase_words()
