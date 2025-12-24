import numpy as np
x=np.array([0,0,0,255,255,255,0,0,0,0,255,255,255,0,0,255])
for i in range (len(x)):
    if x[i] == 255 and x[i-1] == 0:
        print("The index of 255 is ", i)
    elif x[i]==255 and x[i+1]==0:
        print("The index of 255 is ",i)



