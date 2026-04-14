def main():
    # a_list = [[3, 14, 67], [13, 24, 19]]
    rows = int(input("Rows:")) # 5
    col = int(input("Columns: ")) # 4
    list_2 = []
    for r in range(rows):
        list = []
        for c in range(col):
            list.append("0")
        list_2.append(list)
    print(list_2, end = " ")


if __name__ == "__main__":
    main()