td= {'c': 2,'is':2,'b':5,'co':6}
print("The original dictionary: ",td)

k = 2
r = 0

for i in td:
    if td[i] == k:
        r = r+1
print("Frequency of 2 is ",r)
