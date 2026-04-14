class Worker:

    # initialization method
    def __init__(self, name: str, wage: float, hours: float):
        self.name = name
        self.wage = wage
        self.hours = hours

    # reduce a string representation of this worker's information
    def __str__(self)->str:
        return f"{self.name}: ${self.wage} hourly wage, {self.hours} hours worked."

    # print a paycheck to worker resetting hours worked
    def issue_paycheck(self):
        print(f"Printing paycheck for ${self.unpaid_wages()} written to {self.name}")
        self.hours = 0

    # return amount owed to worker, rounded to nearest penny
    def unpaid_wages(self)->float:
        if self.hours <= 40:
            return round(self.wage*self.hours, 2)
        else:
            return round(self.wage*40 + 1.5*self.wage*(self.hours-40), 2)

    # increase/decrease wage (error check that new wage isn't negative)
    def change_wage(self, change):
        if change < 0 and self.wage+change < 0:
            raise ValueError(f"Worker: wage cannot become negative for {self.name}.")
        self.wage += change

    # Increment the number of hours worked (not allowed to decrement hours)
    def add_hours(self, hours):
        if hours < 0:
            raise ValueError(f"Worker: {self.name} annot work negative hours.")
        self.hours += hours

def main():
    # instantiate an object named worker1, initializing name to "Raja Hansen", wage to 15.25, and hours worked to 45
    worker1 = Worker("Raja Hansen", 15.25, 45)

    # instantiate an object named worker2, initializing name to "Elian Reyes", wage to 20.50, and hours worked to 40
    worker2 = Worker("Elian Reyes", 20.50, 40)

    # instantiate an object named worker3, initializing name to "Cameron Scott", wage to 24.75, and hours worked to 25.5
    worker3 = Worker("Cameron Scott", 24.75, 25.5)

    # output the contents of each of the three objects, using the Worker class's __str__ method.
    print(worker1)
    print(worker2)
    print(worker3)

    # output the pay owed for each worker (invoking the appropriate method from the Worker class)
    pay_owed_w1 = worker1.unpaid_wages()
    pay_owed_w2 = worker2.unpaid_wages()
    pay_owed_w3 = worker3.unpaid_wages()
    print(pay_owed_w1)
    print(pay_owed_w2)
    print(pay_owed_w3)
    # issue a paycheck for worker1 (invoking the appropriate method from the Worker class)
    worker1.issue_paycheck()
    # output the pay now owed to worker1
    print(pay_owed_w1)
    # give worker2 a $1.50/hour raise
    worker2.change_wage(1.50)
    # increase worker3's hours worked by 15,
    worker3.add_hours(15)
    # and reduce worker3's wage by $0.50
    worker3.change_wage(-0.50)
    # output the pay owed to worker1, worker2 and worker3
    worker1.add_hours(40)
    print(worker1)
    print(worker2)
    print(worker3)
    pay_owed_w1 = worker1.unpaid_wages()
    pay_owed_w2 = worker2.unpaid_wages()
    pay_owed_w3 = worker3.unpaid_wages()
    print(pay_owed_w1)
    print(pay_owed_w2)
    print(pay_owed_w3)
    

if __name__ == "__main__":
    main()