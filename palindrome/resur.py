def is_palindrome(s,i,j):
    
    if i>=j:
        return True
    if s[i]!=s[j]:
        return False
    return is_palindrome(s,i+1,j-1)

s="saiias"
if is_palindrome(s,0,len(s)-1):
    print("yes")
else:
    print("no")