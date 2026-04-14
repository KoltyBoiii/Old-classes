def main():
    num1 = int(input("Enter an integer. "))
    while num1 >= 0:
        num1 = num1 ** 2
        print(num1)
        num1 = int(input("Enter another number. "))
    print("You entered a negative number. ")


if __name__ == "__main__":
    main()