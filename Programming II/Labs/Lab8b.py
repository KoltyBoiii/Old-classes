class Student:
    def __init__(self, first, last, gpa):
        self.first = first # first name
        self.last = last   # last name
        self.gpa = gpa     # grade point average

    def __str__(self)->str:
        return self.first + ' ' + self.last + ' (GPA: ' + str(self.gpa) + ')'

class Course:
    def __init__(self):
        self.roster = []  # list of Student objects

    def add_student(self, student):
        self.roster.append(student)

    # TODO: implement this function
    def __str__(self)->str:
        for student in self.roster:
            return str(self.roster(Course(Student(self.first, self.last, self.gpa))))
    
    # TODO: implement this function
    # return a list of all students with a GPA of at least 3.5
    def get_deans_list(self):
        pass

# Don't edit the code below
def main():
    course = Course() #this only makes the roster list

    course.add_student(Student('Henry', 'Nguyen', 3.5)) #adding 4 students to the roster list from the class Student
    course.add_student(Student('Brian', 'Stern', 2.0))
    course.add_student(Student('Lynda', 'Robinson', 3.2))
    course.add_student(Student('Sonya', 'King', 3.9))

    print(course)

    deans_list = course.get_deans_list()
    print("Dean's list:")
    for student in deans_list:
        print(student)


if __name__ == "__main__":
    main()