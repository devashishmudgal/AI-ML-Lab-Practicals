tp = 90
tn = 820
fp = 60
fn = 30

ac = (tp+tn)/(tp+tn+fp+fn)
pr = tp/(tp+fp)
re = tp/(tp+fn)

print("TP:", tp)
print("TN:", tn)
print("FP:", fp)
print("FN:", fn)

print("Accuracy:", ac*100)
print("Precision:", pr*100)
print("Recall:", re*100)