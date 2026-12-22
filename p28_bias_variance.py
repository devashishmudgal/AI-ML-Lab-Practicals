import numpy as np

x = np.array([1,2,3,4,5])
y = np.array([2,4,6,8,10])

xt = np.array([6,7,8])
yt = np.array([12,14,16])

for d in [1,2,4]:
    p = np.poly1d(np.polyfit(x,y,d))

    tr = p(x)
    te = p(xt)

    e1 = np.mean((y-tr)**2)
    e2 = np.mean((yt-te)**2)

    print("Degree:", d)
    print("Train Error:", round(e1,4))
    print("Test Error:", round(e2,4))