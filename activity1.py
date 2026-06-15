medical_cause = input("Did you have a medical cause? (yes/no): ").strip().upper()
if medical_cause == "YES":
    print("you are allowed")
else:
    atten = int(input("Enter the attendance of the students: "))
    if atten >= 75:
        print("you are allowed")
    else:
        print("you are not allowed")