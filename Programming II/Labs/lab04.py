import time
def find_max(some_list: list)->int:
    max = some_list[0][0]
    for row_index in range(len(some_list)):
        for col_index in range(len(some_list[row_index])):
            if some_list[row_index][col_index] > max:
                max = some_list[row_index][col_index]
    return  max


def normalize(some_list: list)->list:
    max_value = find_max(some_list)
    scaled = [[some_list[row_i][col_i]/ max_value for col_i in range(len(some_list[row_i]))] for row_i in range(len(some_list))]
    return scaled

def main():
    for n in [50, 100, 150]:
        nested_list = [[j*n + i + 1 for i in range(n)] for j in range(n)]
        # Time the following function call, with a variety of values for n:
        start_time = time.perf_counter()
        scaled = normalize(nested_list)
        end_time = time.perf_counter()
        print("For n = ", n , " Elapsed time: ",(end_time - start_time), "seconds.")

# Run the program:
if __name__ == '__main__':
    main()