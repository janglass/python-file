# 내장 / 외장 라이브러리 
import random # 내장 라이브러리 
# a = random.randint(1,100) # 1부터 100까지 정수값 반환
# 업앤다운  56  input = 40 56>40 "더 높에 입력해주세요!"

n = 56
while True:
    count = 0
    x = input("게임을 원하시면 1번, 아니라면 2번을 눌러주세요.")
    if x == "1":
        print("게임을 시작합니다.")
        count +=1 
        while True:
            q = int(input("정답을 맞혀주세요!"))
            if q > n:
                count +=1
                print("입력하신 숫자보다 더 낮게 입력해주세요!")
            elif q < n:
                count +=1
                print("입력하신 숫자보다 더 높게 입력해주세요!")
            else:
                print(f"정답입니다! {n} 이였고, 시도횟수는 {count} 였습니다!")
                break   
    elif x == "2":
        print("게임을 종료합니다.")
        break
    