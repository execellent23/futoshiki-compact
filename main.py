import os
b, = os.listdir('/input')
n, *a = map(int, open('/input/'+b).read().replace('>','-1').replace('<','1').split())
def main():
 if all(not a[a[j+1]+a[j]*n+~n]*a[a[j+4]+a[j+3]*n+~n] or a[a[j+1]+a[j]*n+~n]*a[j+2] < a[a[j+4]+a[j+3]*n+~n]*a[j+2] for j in range(n*n+1, len(a), 5)):
  for i in range(n*n):
   if not a[i]:
    for d in range(1, n+1):
     if d not in a[i-i%n:][:n]+a[i%n:n*n:n]:
      a[i] = d
      main()
    a[i] = 0
    return
  print(*a[:n*n], file = open('/output/'+b[:-2]+'out', 'w'))
  exit()
main()
