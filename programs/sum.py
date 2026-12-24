import sys,re
s=b=0
for l in sys.stdin.read().split():
 if re.fullmatch(r'-?\d+',l):s+=int(l)
 else:b+=1
print(s,b)
