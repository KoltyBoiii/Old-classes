# change name below to match the name of the .py file with your program
from vroegindewey_pico_fermi_bagels import *
# count_matches
# consumes a guess and an answer which are three symbol words
# produces a tuple (f, p) where f is the number of Fermi and p is the number of
# Pico
# as determined by the Game: Pico Fermi Bagels
def test_count_matches() :
# example tests
    assert count_matches( '123', '456' ) == (0, 0)
# 4 is in the correct place so one fermi is expected
    assert count_matches( '456', '412' ) == (1, 0)
# 7 is in the answer but in the wrong location so one pico is expected
    assert count_matches( '789', '172' ) == (0, 1)
# add more tests below
    assert count_matches( '123', '213') == (1, 2)
    assert count_matches( '123', '124') == (2, 0)
    assert count_matches( '123', '312') == (0, 3)
# detect_duplicates
# consumes a three symbol word and determines if there are any duplicate symbols
# produces True if there are duplicate symbols and False otherwise
def test_detect_duplicates() :
    assert detect_duplicates( '123' ) == False
    assert detect_duplicates( '154' ) == False
    assert detect_duplicates( '267' ) == False
    assert detect_duplicates( '111' ) == True # Expected output: The guess cannot have repeated numbers, try again.
    assert detect_duplicates( '122' ) == True # Expected output: The guess cannot have repeated numbers, try again.
    assert detect_duplicates( '221' ) == True # Expected output: The guess cannot have repeated numbers, try again.
#detect_duplicates returned False'
# add more tests below
# random_code
# produces a three symbol word with no duplicates
# How can we test this?
def test_random_code() :
    result = random_code()
    if len(result) == 3:
        print("The length of the random generated number is 3.")
        if result[0] == result[1] or result[0] == result[2] or result[1] == result[2]:
            print("There are repeated numbers in the random generated number.")
            return False
        else:
            print("There are no repeated numbers in the random generated number.")
            return True
    else:
        return False
# is result the correct length?
# does each element appear exactly once?
    if result[0] == result[1] or result[0] == result[2] or result[1] == result[2]:
        print("There are repeated numbers in the random generated number.")
    else:
        print("There are no repeated numbers in the random generated number.")
# output_result
# consumes a tuple (f, p) where f is the number of Fermi and p is the number of
    # Pico
# as determined by the Game: Pico Fermi Bagels
# produces a string which contains the word Fermi repeated f times and the word
# Pico repeated p times
# How can we test this?
# What are all the possibilities for (f, p) ?
def test_output_result():
    assert output_result( (0, 0) ) == 'Bagels!'
    assert output_result( (1, 0) ) == 'Fermi! '
    assert output_result( (0, 1) ) == 'Pico! '
    assert output_result( (1, 2) ) == 'Fermi! Pico! Pico! '
    assert output_result( (2, 1) ) == 'Fermi! Fermi! Pico! '
    assert output_result( (2, 0) ) == 'Fermi! Fermi! '
    assert output_result( (3, 0) ) == 'Fermi! Fermi! Fermi! '
    assert output_result( (1, 1) ) == 'Fermi! Pico! '
    assert output_result( (0, 3) ) == 'Pico! Pico! Pico! '
# add more tests below
def main():
    test_random_code()
    test_count_matches()
    test_output_result()
    test_detect_duplicates()
    print("All tests passed.")

if __name__ == "__main__":
    main()