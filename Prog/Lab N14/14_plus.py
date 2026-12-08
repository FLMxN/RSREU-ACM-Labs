s1 = input()
s2 = input()
s3 = input()

lenght = sum([1 for x in s1 if x==s2])*len(s3) - sum([1 for x in s1 if x==s2])*len(s2) + len(s1)
print(lenght)
cnt = 0
while lenght>=cnt:
    if s2 in s1[:cnt]:
        s1 = s1[:cnt-len(s3)+1]+s3+s1[cnt:]
    cnt += 1

print(s1)
