def extra_enumerate(iterable):
    total = sum(iterable)
    cum = 0
    for i, elem in enumerate(iterable):
        cum += elem
        frac = cum / total if total != 0 else 0
        yield i, elem, cum, frac
if __name__ == "__main__":
    x = [1, 3, 4, 2]
    for i, elem, cum, frac in extra_enumerate(x):
        print(elem, cum, round(frac, 1))

