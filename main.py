import os
f,=os.listdir('/input')
n,*a=open('/input/'+f).read().split()
R='123456789'[:int(n)]
g={r+c:a.pop(0)for r in R for c in R}
def solve():
  for cell in g:
    if g[cell]=='0':
      for digit in R:
        if all(g[cell[0]+x]!=digit!=g[x+cell[1]] for x in R):
          g[cell]=digit
          if all(g[a[i]+a[i+1]]=='0' or g[a[i+3]+a[i+4]]=='0' or (g[a[i]+a[i+1]]<g[a[i+3]+a[i+4]])!=(a[i+2]=='>') for i in range(1,len(a),5)): solve()
      g[cell]='0'
      return
  exit(print(*g.values(),file=open('/output/'+f[:-2]+'out','w')))
solve()
