s1 = input()
s2 = input()
s3 = input()

for i in range(len(s1)):
    if s2 in s1[:i]:
        s1 = s1[:i-len(s3)]+s3+s1[i:]

print(s1)
