def frange(start, stop=None, step=1.0):
    if stop is None:
        stop = start
        start = 0.0
    x = float(start)
    step = float(step)
    if step == 0:
        raise ValueError("step must not be zero")
    if step > 0:
        while x < stop:
            yield round(x, 10)
            x += step
    else:
        while x > stop:
            yield round(x, 10)
            x += step
if __name__ == "__main__":
    for v in frange(1, 5, 0.1):
        print(v)

