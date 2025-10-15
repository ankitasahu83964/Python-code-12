
T = int(input())
for i in range(T):
    X, Y = map(int, input().split()) 
    a = X
    b = Y
    while b != 0:
        temp = b
        b = a % b
        a = temp
    gcd = a
    lcm = (X * Y) // gcd
    print(gcd, lcm)