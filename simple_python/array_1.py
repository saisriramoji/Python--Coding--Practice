from array import *
vals= array('i', [5,9,0])

newArr=array(vals.typecode, (a*a for a in vals))

for e in newArr:
    print(e)
arr= array('i', [])
n=int(input("enter the length of the array"))

for i in range(n):
    x=int(input("enter the next value"))
    arr.append(x)

print(arr)

val=int(input("enter the value for seach"))

k=0
for w in arr:
    if e==val:
        print(k)
        break

    k=k+1

print(arr.index(val))