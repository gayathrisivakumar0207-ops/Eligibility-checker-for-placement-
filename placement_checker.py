print("====== Placement Eligibility Checker ======")

name = input("Enter Student Name: ")
reg_no = input("Enter Register Number: ")

cgpa = float(input("Enter CGPA: "))
tenth = float(input("Enter 10th Percentage: "))
twelfth = float(input("Enter 12th Percentage: "))
backlogs = int(input("Enter Number of Active Backlogs: "))
attendance = float(input("Enter Attendance Percentage: "))

print("\n------ Result ------")

if cgpa >= 7.0 and tenth >= 60 and twelfth >= 60 and backlogs == 0 and attendance >= 75:
    print("Student Name :", name)
    print("Register No. :", reg_no)
    print("Status : ELIGIBLE for Placement")
else:
    print("Student Name :", name)
    print("Register No. :", reg_no)
    print("Status : NOT ELIGIBLE for Placement")

    print("\nReason(s):")

    if cgpa < 7.0:
        print("- CGPA should be at least 7.0")

    if tenth < 60:
        print("- 10th Percentage should be at least 60%")

    if twelfth < 60:
        print("- 12th Percentage should be at least 60%")

    if backlogs > 0:
        print("- No active backlogs allowed")

    if attendance < 75:
        print("- Attendance should be at least 75%")
