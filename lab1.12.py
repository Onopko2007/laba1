def get_frames(signal, size=1024, overlap=0.5):
    if not 0 <= overlap < 1:
        raise ValueError("overlap must be in [0, 1)")
    if size <= 0:
        raise ValueError("size must be positive")
    step = int(size * (1 - overlap)) or 1  # шаг сдвига окна
    n = len(signal)
    i = 0
    while i + size <= n:
        yield signal[i:i + size]
        i += step
if __name__ == "__main__":
    sig = list(range(20))
    for fr in get_frames(sig, size=8, overlap=0.5):
        print(fr)

