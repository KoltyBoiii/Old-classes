import time



class Date:
    month_len =[31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    def __init__(self, month: int = 1, day: int = 1, year: int = 1970):
        self.month = month
        self.day = day
        self.year = year
#  A method named __str__ that returns a string which represents the date.
#  As an example, for the date November 4, 2007 the function should return the string "11/4/2007".
#  The __str__ method should return the string "Invalid date" if the month number is invalid
    def __str__(self)->str:
        if self.year % 4 == 0 or self.year % 400 == 0:
            self.month_len[1] = 29
        if self.month > 12 or self.month < 0:
            return "Invalid date"
        if self.day > self.month_len[self.month - 1] or self.day <= 0:
            return "Invalid date"
        if self.year <= 0:
            return "Invalid date"
        return f"{self.month}/{self.day}/{self.year}"
    
    def is_valid(self):
        return self.month <= 12 and self.month >= 1
        return self.day < self.month_len[self.month] and self.day > 0
        return self.year > 0
    
    def format_in_words(self)->str:
        month_name = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
        if self.is_valid():
            return f"{month_name[self.month - 1]} {self.day}, {self.year}"
        else:
            return "Invalid date"
    
    def is_leap_year(self):
        if self.year % 4 == 0:
            return True
        elif self.year % 400 == 0:
            return True
        elif self.year % 100 == 0:
            return False
        
    def advance(self):
        if self.year % 4 == 0 or self.year % 400 == 0:
            self.month_len[1] = 29
        if self.day < self.month_len[self.month - 1]:
            self.day += 1
        elif self.day + 1 > self.month_len[self.month - 1]:
            self.month += 1
            self.day = 1
        if self.month + 1 > len(self.month_len):
            self.year += 1
            self.month = 1
            self.day = 1  


    def day_of_year(self)->int:
        if self.year % 4 == 0 or self.year % 400 == 0:
            self.month_len[1] = 29
        total = 0
        for i in range(self.month): 
             total += self.month_len[i]
        return total - (self.month_len[self.month - 1] - self.day)
    

    #  A method called format_in_words() that returns a string representing the date. As an example, for the date November
    #  4, 2007, the function should return the string "November 4, 2007". For your convenience and accuracy, here are the
    #  spellings of the months: January, February, March, April, May, June, July, August, September, October, November, December. 
    #  The format_in_words method should return the string "Invalid date" if the month number is invalid.

def main():
    # To properly test your class, do not change the code below
    # three date objects get created by the code below:
    month = int(input("What month number is it: "))
    day = int(input("What day of the month is it: "))
    year = int(input("What year is it: "))
    today = Date(month, day, year)
    default = Date()

    print(f"Todays date is: {today}")

    format = today.format_in_words()
    print(f"Todays date in words is: {format}")

    num_day = today.day_of_year()
    print(f"It is day {num_day} of the year")

    leap = today.is_leap_year()
    if leap == True:
        print("It is a leap year.")
    else:
        print("It is not a leap year.")

    today.advance()
    print(f"Tomorrow's date is: {today}")


if __name__ == "__main__": 
    main()
    # test_date()
    # print("Your code passed all tests")