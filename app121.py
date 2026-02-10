def fac(n):
    if n == 1 or n == 0:
        return 1
    
    return n * fac(n-1)



print(fac(5)) 
def print1toN(n, N, chicken=0):
    if n > N:
        print(f"TIME COMPLEXITY: O({chicken})")
        print(f"SPACE COMPLEXITY: O({chicken})")
        return
    print(n)
    print1toN(n + 1, N, chicken + 1)
N = 15
print1toN(1, N)