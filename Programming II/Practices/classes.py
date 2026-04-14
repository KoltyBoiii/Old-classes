class Worker:
    def __init__(self, name: str, wage: float, hours: int, DoB: str, position: str):
        self.name = name
        self.wage = wage
        self.hours = hours
        self.DoB = DoB
        self.position = position
    def __str__(self)-> str:
        return f"{self.name}: {self.DoB}, {self.position}"
    def issue_paycheck(self):
        print(self.name, "Print pay check of Amount:", self.wage * self.hours)
    def update_hours(self, h):
        self.hours = h

def main():
    worker1 = Worker("ABC", 15.9, 8, 1990, "ABC")
    worker2 = Worker("VBC", 12.9, 9, 1991, "ABC")
    worker3 = Worker("CBC", 11.9, 4, 1992, "ABC")

    print(worker1)
    print(worker2)
    print(worker3)

    worker1.issue_paycheck()
    worker2.issue_paycheck()
    worker3.issue_paycheck()

if __name__ == "__main__":
    main()