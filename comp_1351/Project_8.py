

def majors(file, first, last):
    courses = []
    course = ""
    cred_hours = 0
    total_gpa_hours = 0
    total_mgpa_hours = 0
    gpa = 0
    gpa_1 = 0
    gpa_2 = 0
    maj_credit_hours = 0
    major_gpa = 0
    x = 0
    try:
        with open(file, 'r') as a_file:
            for line in a_file:
                strip_line = line.strip()
                courses.append(strip_line)
    except FileNotFoundError:
        print("file not found")
        return 0
    major = input("What is the students major?: ")
    for line in courses:
        #access the first line as a list
        course = ""
        course += str(courses[x])
        course_list = course.split(',')
        cred_hours += float(course_list[3])
        if course_list[4] == "F":
            cred_hours -= float(course_list[3])
        if major in course_list:
            maj_credit_hours += float(course_list[3])    

        
        if course_list[4] == "A" or course_list[4] == "A+":
            gpa_1 += 4.0 * int(course_list[3])
        if course_list[4] == "A-":
            gpa_1 += 3.7 * int(course_list[3])
        if course_list[4] == "B+":
            gpa_1 += 3.3 * int(course_list[3])
        if course_list[4] == "B":
            gpa_1 += 3.0 * int(course_list[3])
        if course_list[4] == "B-":
            gpa_1 += 2.7 * int(course_list[3])
        if course_list[4] == "C+":
            gpa_1 += 2.3 * int(course_list[3])
        if course_list[4] == "C":
            gpa_1 += 2.0 * int(course_list[3])
        if course_list[4] == "C-":
            gpa_1 += 1.7 * int(course_list[3])
        if course_list[4] == "D+":
            gpa_1 += 1.3 * int(course_list[3])
        if course_list[4] == "D":
            gpa_1 += 1.0 * int(course_list[3])
        if course_list[4] == "F":
            gpa_1 += 0.0 * int(course_list[3])
        
        total_gpa_hours += float(course_list[3])
        if course_list[4] == "P" or course_list[4] == "T":
            total_gpa_hours -= float(course_list[3])
        gpa = gpa_1 / total_gpa_hours

        if major in course_list:
            if course_list[4] == "A" or course_list[4] == "A+" or course_list[4] == "A-":
                gpa_2 += 4.0 * int(course_list[3])
            # if course_list[4] == "A-":
            #     gpa_2 += 3.7 * int(course_list[3])
            if course_list[4] == "B+":
                gpa_2 += 3.3 * int(course_list[3])
            if course_list[4] == "B":
                gpa_2 += 3.0 * int(course_list[3])
            if course_list[4] == "B-":
                gpa_2 += 2.7 * int(course_list[3])
            if course_list[4] == "C+":
                gpa_2 += 2.3 * int(course_list[3])
            if course_list[4] == "C":
                gpa_2 += 2.0 * int(course_list[3])
            if course_list[4] == "C-":
                gpa_2 += 1.7 * int(course_list[3])
            if course_list[4] == "D+":
                gpa_2 += 1.3 * int(course_list[3])
            if course_list[4] == "D":
                gpa_2 += 1.0 * int(course_list[3])
            if course_list[4] == "F":
                gpa_2 += 0.0 * int(course_list[3])
            total_mgpa_hours += float(course_list[3])
            if course_list[4] == "P" or course_list[4] == "T":
                total_mgpa_hours -= float(course_list[3])
            
        # print(gpa_2)
        # print(total_mgpa_hours)
        #print(major_gpa)
        # print(cred_hours)
        # print(maj_credit_hours)

        x += 1
        del course_list
    major_gpa = gpa_2 / total_mgpa_hours
    print(f"Name: {first} {last}")
    print(f"Major: {major}")
    print(f"University credit hours:{cred_hours}")
    print(f"GPA: {gpa:.2f}")
    print(f"Major credit hours: {maj_credit_hours}")
    print(f"Major GPA: {major_gpa:.2f}")

'hey'

if 'h' in 'hey'

        
        
    
        
    



def main():
    first = input("What is your first name?: ")
    last = input("What is your last name?: ")
    file = first + "_" + last + ".txt"
    majors(file, first, last)


if __name__ == "__main__":
    main()