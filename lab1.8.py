import random
import math
def extend_to_power_of_two():
    n = random.randint(1, 10000)
    print(f"Сгенерировано n = {n}")
    arr = [random.randint(-100, 100) for _ in range(n)]
    power = 2 ** math.ceil(math.log2(n))
    print(f"Ближайшая сверху степень двойки: {power}")
    zeros_to_add = power - n
    arr.extend([0] * zeros_to_add)

    print(f"Итоговая длина массива: {len(arr)}")
if __name__ == "__main__":
    extend_to_power_of_two()
