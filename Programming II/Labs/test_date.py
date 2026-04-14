from Homework4 import *

def test_initialize():
    print("Testing initialization...")
    test_day = Date(4,30,2007)
    if test_day.day != 30 or test_day.month != 4 or test_day.year != 2007:
        print("Error in initializing instance variables when instantiating an object")


def test_string_methods():
    print("Testing __str__()...")
    one_day = Date(1, 20, 2025)
    default_day = Date()
    another_day = Date(11, 15, 1887)
    if one_day.__str__() != "1/20/2025":
        print(f"Error in converting date to string. You said {one_day.__str__()} and it should have been 1/20/2025")
    if default_day.__str__() != "1/1/1970":
        print(f"Error in converting date to string. You said {default_day.__str__()} and it should have been 1/1/1970")
    if another_day.__str__() != "11/15/1887":
        print(f"Error in converting date to string. You said {another_day.__str__()} and it should have been 11/15/1887")

def test_default_values():
    print("Testing default dates...")
    epoch = Date()
    if epoch.day != 1 or epoch.month != 1 or epoch.year != 1970:
        print("Error in default date when using Date(), should be 1/1/1970")
    default_year = Date(5, 30)
    if default_year.month != 5 or default_year.day != 30 or default_year.year != 1970:
        print("error in default date when using Date(5/30), should be 5/30/1970")

def test_leap_year():
    print("Testing is_leap_year()...")
    if not Date(1,1,1984).is_leap_year():
        print("Your code determines 1984 is not a leap year, and it should be.")
        return False
    elif Date(1,1,1985).is_leap_year():
        print("Your code determines 1985 is  a leap year, and it should not be.")
        return False    
    elif Date(1,1,1582).is_leap_year() or Date(1,1,0).is_leap_year():
        print("Years 1582 and prior should not be identified as leap years.")
        return False
    elif Date(1,1,1900).is_leap_year():
        print("Your code determines 1900 is a leap year, and it should not be")
        return False
    elif not Date(1,1,2000).is_leap_year():
        print("Your code determines 2000 is not a leap year, and it should be")
        return False
    
def test_format_invalid_months():
    print("Testing that format_in_words() works for invalid months...")
    test_day1 = Date(-1,5,1930)
    try: test_day1.format_in_words()
    except IndexError as e:
        print(f"{e} If month is less than 1, format_in_words should output 'Invalid date'")
    if test_day1.format_in_words() != 'Invalid date':
        print("If month is less than 1, format_in_words should output 'Invalid date'")
    test_day2 = Date(13,5,1930)
    try: test_day2.format_in_words()
    except IndexError as e:
        print(f"{e} If month is greater than 12, format_in_words should output 'Invalid date'")
    if test_day2.format_in_words() != 'Invalid date':
        print("If month is greater than 12, format_in_words should output 'Invalid date'")
    return True

def test_is_valid():
    print("Testing that is_valid() works...")
    valid_day = Date(7,9,1940)
    invalid_day1 = Date(0,12,2023)
    invalid_day2 = Date(13, 5, 2023)
    if not valid_day.is_valid:
        print("7/9/1940 is a valid day, but your code calls it invalid")
        return False
    if invalid_day1.is_valid():
        print("0/12/2023 is an invalid day, but your code calls it valid")
        return False
    if invalid_day2.is_valid():
        print("13/5/2023 is an invalid day, but your code calls it valid")
        return False
    if (not Date(1,31,2000).is_valid() or Date(1,32,2000).is_valid() or
        not Date(3,31,2000).is_valid() or Date(3,32,2000).is_valid() or
        not Date(4, 30, 2000).is_valid() or Date(4, 31, 2000).is_valid() or
        not Date(5, 31, 2000).is_valid() or Date(5,32,2000).is_valid() or
        not Date(6, 30, 2000).is_valid() or Date(6,31,2000).is_valid() or
        not Date(7, 31, 2000).is_valid() or Date(4,32,2000).is_valid() or
        not Date(8, 31, 2000).is_valid() or Date(8,32,2000).is_valid() or
        not Date(9, 30, 2000).is_valid() or Date(9,31,2000).is_valid() or
        not Date(10, 31, 2000).is_valid() or Date(10,32,2000).is_valid() or
        not Date(11, 30, 2000).is_valid() or Date(11,31,2000).is_valid() or
        not Date(12, 31, 2000).is_valid() or Date(12,32,2000).is_valid()):
        print("Your is_valid method is not correctly identifying the lengths of months.")
        return False
    
def test_month_length_february():
    print("Testing that february month lengths are correctly checked...")
    if (not Date(2,29,1984).is_valid() or Date(2,30,1984).is_valid() or
        not Date(2,28,1985).is_valid() or Date(2,29,1985).is_valid() or
        not Date(2, 28, 1900).is_valid() or Date(2, 29, 1900).is_valid() or
        not Date(2, 29, 2000).is_valid() or Date(2, 30, 2000).is_valid()):
        print("Your is_valid method is not correctly identifying the lengths of February.")

def test_advance():
    print("Testing the advance() method...")
    test1 = Date(1, 12, 2000)
    test2 = Date(1, 31, 2000)
    test3 = Date(2, 28, 1984)
    test4 = Date(2, 29, 1984)
    test5 = Date(2, 28, 1985)
    test6 = Date(11, 30, 2022)
    test7 = Date(12, 31, 2022)
    test1.advance()
    test2.advance()
    test3.advance()
    test4.advance()
    test5.advance()
    test6.advance()
    test7.advance()
    if test1.month != 1 or test1.day != 13 or test1.year != 2000:
        print("Advancing from 1/12/2000 to 1/13/2000 produced incorrect result")
    if test2.month != 2 or test2.day != 1 or test2.year != 2000:
        print("Advancing from 1/31/2000 to 2/1/2000 produced incorrect result")
    if test3.month != 2 or test3.day != 29 or test3.year != 1984:
        print("Advancing from 2/28/1984 to 2/29/1984 produced incorrect result")
    if test4.month != 3 or test4.day != 1 or test3.year != 1984:
        print("Advancing from 2/29/1984 to 3/1/1984 produced incorrect result")
    if test5.month != 3 or test5.day != 1 or test5.year != 1985:
        print("Advancing from 2/28/1985 to 3/1/1985 produced incorrect result")
    if test6.month != 12 or test6.day != 1 or test6.year != 2022:
        print("Advancing from 11/30/2022 to 12/1/2022 produced incorrect result")
    if test7.month != 1 or test7.day != 1 or test7.year != 2023:
        print("Advancing from 12/31/2022 to 1/1/2023 produced incorrect result")

def test_day_of_year():
    print("Testing day_of_year()...")
    if Date(1, 1, 2000).day_of_year() != 1:
        print("1/1/2000 should be day 1 of the year")
        return False
    if Date(2,1,2000).day_of_year() != 32:
        print("2/1/2000 should be day 32 of the year")
        return False
    if Date(3,10,2007).day_of_year() != 69:
        print("3/10/2007 should be day 69 of the year")
        return False
    if Date(12,31,2006).day_of_year() != 365:
        print("12/31/2006 should be day 365 of the year")
        return False
    if Date(8,23,2007).day_of_year() != 235:
        print("8/23/2007 should be day 235 of the year")
        return False
    if Date(8,23,2020).day_of_year() != 236:
        print("8/23/2020 should be day 236 of the year")
        return False
    if Date(12,31,2020).day_of_year() != 366:
        print("12/31/2020 should be day 366 of the year")
        return False

if __name__ == "__main__":
    test_initialize()
    test_string_methods()
    test_default_values()
    test_format_invalid_months()
    test_is_valid()
    test_month_length_february()
    test_advance()
    test_day_of_year()