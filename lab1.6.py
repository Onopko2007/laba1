def print_unique_chars():
    text = input("Введите предложение: ")
    unique = [ch for ch in text if text.count(ch) == 1]
    print("Символы, встречающиеся один раз:")
    print("".join(unique))
if __name__ == "__main__":
    print_unique_chars()
