def main():
    #get a meter variable from the user
    du = float(input("Enter the height in meters: "))
    
    #checks if meter is greater or equal to zero
    if du >= 0:
        #converts meters to inches
        inch = du * 39.3701
        #converts inches to feet
        feet = int(inch // 12)
        #gets the remainder of inches from the conversion of inches to feet
        inch2 = inch % feet
        
        #prints formatted inch 2 decimal places right
        print("A height of ",du, "meters is ",feet, "feet and "f"{inch2:.2f}", "inches. ")
        #if meter is less than 0, invalid
    else:
        print("Not a valid number to use in this situation.")


if __name__ == "__main__":
    main()

#// %