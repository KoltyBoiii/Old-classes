import numpy as np

def main():
    arr = np.array([[j + i for j in range(3)] for i in range(3)])
    print(arr)

    for row in range(len(arr[0])):
        col_value = 1
        for col in range(len(arr)):
            col_value *= arr[col][row]
        print(f'product of col {row}: {col_value}')

    for row in range(len(arr)):
        row_val = 0
        for col in range(len(arr[row])):
            row_val += col
        print(f'sum of row {row}: {row_val}')



if __name__ == "__main__":
    main()

