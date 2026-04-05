def pre_process(a=0.97):
    def decorator(func):
        def wrapper(s):
            if not s:
                return func(s)
            filtered = s[:]  
            for i in range(1, len(filtered)):
                filtered[i] = filtered[i] - a * filtered[i - 1]
            return func(filtered)
        return wrapper
    return decorator
@pre_process(a=0.93)
def plot_signal(s):
    for sample in s:
        print(sample)
if __name__ == "__main__":
    data = [1, 2, 3, 4, 5]
    plot_signal(data)

