d = [
    ("Sunny","No"),
    ("Sunny","No"),
    ("Rainy","Yes"),
    ("Rainy","Yes"),
    ("Cloudy","Yes"),
    ("Sunny","No")
]

w = "Rainy"

n = len(d)
y = sum(1 for x,z in d if z == "Yes")
no = n-y

py = y/n
pn = no/n

v = set(x for x,z in d)

cy = sum(1 for x,z in d if x == w and z == "Yes")
cn = sum(1 for x,z in d if x == w and z == "No")

ly = (cy+1)/(y+len(v))
ln = (cn+1)/(no+len(v))

sy = py*ly
sn = pn*ln

print("Yes:", sy)
print("No:", sn)

if sy > sn:
    print("Prediction: Yes")
else:
    print("Prediction: No")