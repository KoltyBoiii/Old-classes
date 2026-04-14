import numpy as np


def main():
    # arr1 = np.ones(50, dtype = int)

    # np.random.seed(23)
    # rand_array = np.random.randint(low=-10, high = 10, size = 10000000)
    # # insert your code below:
    # neg_num = np.count_nonzero(rand_array < 0)
    # print(neg_num)

    # # Create an array with 100 random values
    # np.random.seed(11072024)
    # arr = np.random.randint(low = 0, high = 1000, size = 100)
    # max_arr = np.argmax(arr)
    # print(max_arr)
    # arr[[max_arr, -1]] = arr[[-1, max_arr]]
    # max_arr = np.argmax(arr)
    # print(max_arr)
    # print(arr)

    import numpy as np
    # this array can hold up to 100 numbers
    # Do not change the code below.
    np.random.seed(13)
    numbers = np.zeros(100, dtype = int)
    for i in range(20):
        # generate a single random integer, loading one at a time into the array
        numbers[i] = np.random.randint(1, 100)
    print(numbers)
    arr = np.concatenate(([0], numbers[:-1]))
    print(arr)
    # Notice that the array has a capacity 100, but contains only 20 random values
    # Now insert a 0 at the start of the array. Notice that to do so you
    # will have to first shift the 20 random values down one position in the array
    # Output the contents of the array when you are done.
    pass




if __name__ == "__main__":
    main()