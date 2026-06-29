X = int(input())
N = int(input())

quota = X

for _ in range(N):
    uso = int(input())
    quota = quota - uso + X

print(quota)