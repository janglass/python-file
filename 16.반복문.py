# 반복문
'''for 변수 in 반복횟수/범위:
    print(변수)'''
'''
# 숫자를 반환 받는 for문
for i in range(5): # 0 1 2 3 4
    print(i)
# 문자 자체를 반복하는 for문
for i in range(5): # 0 1 2 3 4
    print("안녕하세요")

for i in range(5): # 0 1 2 3 4
    print(f"{i+1}위 입니다.")

for i in range(1,6): # 1 2 3 4 5 (start, end)
    print(f"{i}위 입니다.")'''

# 실습
""" #300400500
for i in range(300,501,100):
    print(i, end="")

#300400500
for i in range(3,6):
    print(i*100, end="") """
'''
for i in range(1,6,2): #(start, and, step)
    print(i) # 1+step'''
# 3의 배수를 출력하는 코드를 구성
# step 3의 배수
# step 사용하지 않고, if를 사용한 3의 배수
'''
for i in range(3,101,3):
    print(i)
    
for i in range(1,34):
    print(i*3)

for i in range(1,34):
    if i < 100:
        print(i*3)

for i in range(1,100):
    if i % 3 == 0 :
        print(i)'''

# for문 무조건 1개만
f = int(input("몇 층 찍으실 건가요?"))
for i in range(0,f):
    print("*"+i*"*")

f = int(input("몇 층 찍으실 건가요?"))
for i in range(f,0,-1):
    print("*"+i*"*")

f = int(input("몇 층 찍으실 건가요?"))
for i in range(0,f):
    print(" "*(4-i)+"*"+i*"*"*2)


### (추가코드)
n = int(input("몇 층 찍을까요? : "))
for i in range(1, n + 1):
    print("*" * i)
    
n = int(input("몇 층 찍을까요? : "))
for i in range(n, 0, -1):
    print(" " * (n - i) + "*" * i)

n = int(input("몇 층 찍을까요? : "))
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * (2 * i - 1))