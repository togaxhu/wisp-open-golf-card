import sys
n=int(sys.stdin.read());a=[[0]*n for _ in range(n)];x=y=0;dx,dy=1,0
for i in range(1,n*n+1):
 a[y][x]=i
 nx,ny=x+dx,y+dy
 if not(0<=nx<n and 0<=ny<n and a[ny][nx]==0):dx,dy=-dy,dx;nx,ny=x+dx,y+dy
 x,y=nx,ny
w=len(str(n*n))
for r in a:print(' '.join(str(v).rjust(w)for v in r))
