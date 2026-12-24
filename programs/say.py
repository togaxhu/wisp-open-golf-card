import sys,itertools
s,n=sys.stdin.read().split()
for _ in range(int(n)):
 print(s)
 s=''.join(str(len(list(g)))+k for k,g in itertools.groupby(s))
