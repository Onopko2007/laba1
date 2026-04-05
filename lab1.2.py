def check_increasing_sequence():
    my_list = [1, 3, 5, 7, 10, 3] 

    is_increasing = all(my_list[i] < my_list[i + 1] for i in range(len(my_list) - 1))
    print(is_increasing)


if __name__ == "__main__":
    check_increasing_sequence()
