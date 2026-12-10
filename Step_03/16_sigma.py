a = int(input("input a:"))
sigma = 0
for n in range(int(a)+1):
    if(a % 2!=0):
        sigma += float(-1/(2*n+1))
    else:
        sigma += float(1/(2*n+1))
print("pi = %f" %(sigma*4))
