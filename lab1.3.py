def mask_card_number():
    card_number = input("Введите номер дебетовой карты (16 цифр): ")

    if len(card_number) == 16 and card_number.isdigit():
        print(f"{card_number[:4]} **** **** {card_number[-4:]}")
    else:
        print("Некорректный формат номера карты!")

if __name__ == "__main__":
    mask_card_number()
