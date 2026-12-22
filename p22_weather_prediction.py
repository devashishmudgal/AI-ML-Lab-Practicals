h = float(input("Enter humidity: "))
t = float(input("Enter temperature: "))

if h >= 80 and t <= 25:
    print("High Chance of Rain")
elif h >= 60:
    print("Cloudy")
elif t >= 30:
    print("Hot and Sunny")
else:
    print("Pleasant Weather")