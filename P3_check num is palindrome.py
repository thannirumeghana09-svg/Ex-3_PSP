num=int(input())
p=str(num)
if p[::1]==p[::-1]:
    print("its a palindrome")
else:
    print("not a palindrome")