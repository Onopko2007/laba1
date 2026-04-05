def atm_machine():
    denominations = {1000: 10, 500: 20, 100: 50, 50: 100, 10: 200}
    amount = int(input("Введите сумму: "))
    result = {}
    for denom in sorted(denominations, reverse=True):
        if amount >= denom:
            count = min(amount // denom, denominations[denom])
            result[denom] = count
            amount -= count * denom
    if amount == 0:
        print(" + ".join(f"{count}*{denom}" for denom, count in result.items() if count > 0))
    else:
        print("Операция не может быть выполнена!")
if __name__ == "__main__":
    atm_machine()
