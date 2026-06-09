# intern management system

for i in range(2):
    print(i + 1)

    Student_Dict = {}

    Student_Dict["name"] = input("Enter your name: ")
    Student_Dict["cgpa"] = float(input("Enter your cgpa: "))
    Student_Dict["location"] = str(input("Enter your location: "))

    print(Student_Dict)