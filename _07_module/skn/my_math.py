# 사용자 모듈

print("my_math.__name: ", __name__)

# __name__ : 해당 모듈의 이름 출력

# 현재 파일을 실행했을 때        __name__ : __main__
# import 된 곳에서 실행되었을 때 __name__ : skn.my_math

#__main__의 의미: 현재 파일을 기준으로 파이썬이 실행됨
# == 파이썬이 실행된 파일의 코드를 해석 중

if __name__ == '__main__':
    print("my_math.py를 직접 실행")

else:
    print("다른 py파일에 my_math.py가 import")
    print("*"*50)


pi: float = 3.14

x: int = 20

def add(a: int, b: int) -> str:
    return f"{a} + {b} = {a + b}"

# private 변수
# private 변수도 import한 곳에서 호출은 가능
# -> 호출은 되지만, 쓰지 않는 것으로 약속

# 단, import * 에서는 자동으로 제외
__z: str = "hello, my_math"





