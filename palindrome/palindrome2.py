s="hikj"
i=0
j=len(s)-1

while i<j:
    if s[i]==s[j]:

        is_palindrome=True
    else:
        is_palindrome=False
    
    i+=1
    j-=1

if is_palindrome:
    print("True")
else:
    print("False")