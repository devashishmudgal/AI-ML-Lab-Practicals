
from sklearn.metrics import precision_score, recall_score, f1_score

x = [650, 700, 550, 800, 720, 500, 680, 750]
y = [1, 1, 0, 1, 1, 0, 1, 0]

p = []

for s in x:
    if s >= 650:
        p.append(1)
    else:
        p.append(0)

pr = precision_score(y, p)
re = recall_score(y, p)
f1 = f1_score(y, p)

print("Actual:", y)
print("Predicted:", p)
print("Precision:", pr)
print("Recall:", re)
print("F1 Score:", f1)