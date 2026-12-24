import sys
for w in sys.stdin.read().split():
 n=m=int(w);f=[];d=2
 while d*d<=m:
  e=0
  while m%d==0:m//=d;e+=1
  if e:f.append(str(d)+(f'^{e}'if e>1 else''))
  d+=1
 if m>1:f.append(str(m))
 print(n,'=',' * '.join(f))
