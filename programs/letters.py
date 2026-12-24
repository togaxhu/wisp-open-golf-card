import sys,collections
c=collections.Counter(x for x in sys.stdin.read().lower()if x.isalpha())
for k,v in sorted(c.items(),key=lambda x:(-x[1],x[0])):print(k,v)
