import sys
V=dict(I=1,V=5,X=10,L=50,C=100,D=500,M=1000)
t=0
for w in sys.stdin.read().split():
 for i,c in enumerate(w):
  v=V[c];t+=-v if i+1<len(w)and V[w[i+1]]>v else v
o=''
for v,s in[(1000,'M'),(900,'CM'),(500,'D'),(400,'CD'),(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')]:
 while t>=v:o+=s;t-=v
print(o)
