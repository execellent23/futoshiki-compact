import os
f,=os.listdir('/input')
n,*a=open('/input/'+f).read().split()
R='123456789'[:int(n)]
g={r+c:a.pop(0)for r in R for c in R}
def s():
  for k in g:
    if g[k]=='0':
      for v in R:
        if all(g[k[0]+j]!=v!=g[j+k[1]]for j in R):
          g[k]=v
          if all(g[a[j]+a[j+1]]=='0'or g[a[j+3]+a[j+4]]=='0'or(g[a[j]+a[j+1]]<g[a[j+3]+a[j+4]])!=(a[j+2]=='>')for j in range(1,len(a),5)):s()
      g[k]='0'
      return
  exit(print(*g.values(),file=open('/output/'+f[:-2]+'out','w')))
s()
