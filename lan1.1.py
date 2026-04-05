try:
    s = input("Введите вещественное число: ").replace(",", ".")
    number = float(s)

    if number < 0:
        raise ValueError("negative")

    total_kop = round(number * 100)
    rubles = total_kop // 100
    kopecks = total_kop % 100

    print(f"{rubles} руб. {kopecks:02d} коп.")
except ValueError:
    print("Некорректный формат!")

