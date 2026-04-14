class Time:
    def __init__(self, h: int = 0, m: int = 0):
        self.hours = h
        self.minutes = m
    def __str__(self)->str: #always returns a string
        return (f"{self.hours}:{self.minutes}")
    def __eq__(self, that):
        if not isinstance(that, Time):
            return False
        return self.hours == that.hours and self.minutes == that.minutes
    def is_noon(self):
        return self.hours == 12 and self.minutes == 0


time1 = Time(12, 59) # 12 hours 59 minutes
time3 = Time(12, 59) # 12 hours 59 minutes
time2 = Time() # default value 0 hours 0 minutes

print(time1)
print(time2)
print(time3)
print(time1 == time3) # True with __eq__ method
print(time1 == time2) # False
print(time1 == time3) # False, different objects, different memory addresses, without eq method
print(time1.is_noon())
print(time2.is_noon())
print(time3.is_noon())

def main():
    pass


if __name__ == "__main__":
    main()
