import os
b, = os.listdir('/input')
n, *a = map(int, open('/input/'+b).read().replace('>','-1').replace('<','1').split())

def main():
  for j in range(n*n+1, len(a), 5):
    if a[a[j+1]+a[j]*n+~n] and a[a[j+4]+a[j+3]*n+~n] and a[a[j+4]+a[j+3]*n+~n]*a[j+2] < a[a[j+1]+a[j]*n+~n]*a[j+2]:
      return
  for i in range(n*n):
    if not a[i]:
      for d in range(1, n+1):
        if not d in a[i-i%n:][:n]+a[i%n:n*n:n]:
          a[i] = d
          main()
      a[i] = 0
      return
  print(*a[:n * n], file = open('/output/'+b[:-2]+'out', 'w'))
  exit()
main()
