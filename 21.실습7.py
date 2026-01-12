""" # 중첩 for문
for dan in range(2,5):
    print(f"{dan}단")
    for num in range(1,10):
        print(f"{dan} x {num} = {dan * num}") """

# 1
n = int(input("몇 층?: "))
for i in range(n):
    for j in range(n):
        if i == j  :
            print("*"+i*"*")

# 2
n = int(input("몇 층?: "))
for i in range(n,0,-1):
    for j in range(n,-1,-1):
        if i == j  :
            print(i*"*")

# 3
n = int(input("몇 층?: "))
for i in range(n):
    for j in range(n):
        if i == j  :
            print(" " * (n-j) + '*' * (j*2+1))


