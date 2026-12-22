d = [10,20,30,40,50]

mn = min(d)
mx = max(d)

mm = [(x-mn)/(mx-mn) for x in d]

avg = sum(d)/len(d)

var = sum((x-avg)**2 for x in d)/len(d)
sd = var**0.5

st = [(x-avg)/sd for x in d]

print("Original:", d)
print("Min-Max:", mm)
print("Standardization:", st)