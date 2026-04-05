import re
def password_strength():
    """
    Оценивает надежность пароля.
    Критерии:
      - длина
      - наличие строчных, заглавных, цифр, спецсимволов
      - отсутствие только из одной группы (только буквы или только цифры)
    Выводит: 'Слабый', 'Средний' или 'Сильный'.
    """
    pwd = input("Введите пароль: ")
    length = len(pwd)
    has_lower = bool(re.search(r"[a-zа-я]", pwd))
    has_upper = bool(re.search(r"[A-ZА-Я]", pwd))
    has_digit = bool(re.search(r"\d", pwd))
    has_special = bool(re.search(r"[^a-zA-Zа-яА-Я0-9]", pwd))
    score = 0
    if length >= 8:
        score += 1
    if length >= 12:
        score += 1
    score += has_lower + has_upper + has_digit + has_special
    if pwd.isdigit() or pwd.isalpha():
        score -= 1
    if score <= 2:
        level = "Слабый"
    elif score <= 4:
        level = "Средний"
    else:
        level = "Сильный"
    print(f"Надежность пароля: {level}")
if __name__ == "__main__":
    password_strength()

