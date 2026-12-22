a = float(input("Enter attendance: "))
m = float(input("Enter marks: "))

if a >= 75 and m >= 40:
    print("Good Performance")
elif a >= 60 and m >= 25:
    print("Average Performance")
else:
    print("Poor Performance")