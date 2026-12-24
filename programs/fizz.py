import sys
l=sys.stdin.read().split('\n')
n=int(l[0]);r=[x.split() for x in l[1:]if x.strip()]
for i in range(1,n+1):
 print(''.join(w for d,w in r if i%int(d)==0)or i)
