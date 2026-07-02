n=12345
sum_digits=0
while n>0:
    digit=n%10
    sum_digits=sum_digits+digit 
    n=n//10
print(sum_digits)