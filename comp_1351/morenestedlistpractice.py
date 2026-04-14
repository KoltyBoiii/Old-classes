def main():

#2. create a nested list to store the following matrix
    # 1   2   3   4   5   6
    # 2   3   4   5   6   7
    # 3   4   5   6   7   8
    # 4   5   6   7   8   9
    matrix = []
    for j in range(4):
        #create a new row list
        row = []
        #populate the row
        for i in range(6):
            row.append(i+j+1)
        #append the row to the matrix
        matrix.append(row)

    for row in matrix:
        for num in row:
            print(num, end = "  ")
        print()
    
    #Index based
    # r for row, c for col
    for r in range(len(matrix)):
        for c in range(len(matrix[r])):
            print(matrix[r][c], end = "  ")
        print()
    # compute the sum of the top left corner and the bottom right corner
    sum = matrix[0][0] + matrix[-1][-1]
    print(sum)

    #another way
    sum = matrix[0][0] + matrix[len(matrix)-1][len(matrix[0])-1]
    print(sum)
    #print each row
    for row in matrix:
        print(row)
    #print each row without commas or brackets
    for row in matrix:
        for num in row:
            print(num, end = " ")
        print()
    #print the second row
    print(matrix[1])
    #or
    for i in range(len(matrix[1])):
        print(matrix[1][i], end = " ")
    print()
    #print the third column
    for i in range(len(matrix)):
        print(matrix[i][2])
    print()
    #print the diagonal
    for i in range(len(matrix)):
        print(matrix[i][i])
    
if __name__ == "__main__":
    main()