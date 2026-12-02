"""
# 모듈이란?
- .py 파일을 의미
- 프로그램 내 코드 재사용성을 높이기 위해 모듈 단위로 코드를 관리
- 모듈에 작성된 변수, 함수, 클래스 등은 외부에서 import해 사용 가능
- 단, _, __ 시작하는 이름은 "내부용(private)"이라는 관례가 있음
    -> 외부에서 import 해서 사용하는 것을 지양함
- import * -> 모듈 내 모든 변수, 함수, 클래스 가져오기
           -> 단, _, __로 시작하는 변수, 함수, 클래스는 자동 제외
"""

# 파이썬 내장 모듈(.py)인 math 가져오기
import math

print("math.pi:", math.pi)

# dir(모듈명) 내장 함수: 해당 모듈의 사용 가능한 속성/함수 나열
# print("dir(math): ", dir(math))

# 모듈의 이름 확인: 모듈.__name__
print("math.__name__:", math.__name__)

print("__name__:", __name__) # __main__

""" 사용자모듈 가져오기 """
# - 파이썬 패키지로 모듈을 관리
# - skn 폴더를 직접 만들 때는 그 안에 __init__.py 파일도 만든다. 빈 파일이어도 된다.

""" 특정 패키지에서 원하는 모듈 가져오기
from 패키지명 import 모듈명
"""

"""
from skn import my_math
# import된 py 파일(모듈)의 모든 내용이 바로 실행된다.

print("my_math.pi:", my_math.pi)
print("my_math.x:", my_math.x)
print("my_math.__z:", my_math.__z) # private 변수도 호출은 가능
print("my_math.add(10,20):", my_math.add(10,20))

# from skn import my_math
# - skn 패키지에서 my_math.py 가져오기
# --> 내부의 모든 코드가 실행되고 가져와짐

from skn.my_math import *
# - skn 패키지에서 my_math.py의 모든 변수, 함수, 클래스 가져오기
# --> 이때, private 설정된 변수, 함수, 클래스는 제외
# --> 가져온 변수, 함수, 클래스는 현재 파일에 종속된다

print("pi:", pi)
print("x:",x)
# private은 못가져온다
# print("__z:", __z) # NameError: name '__z' is not defined

print(add(100, 200))
"""

# 별칭으로 처리하기
# - 모듈명 대신 지정된 별칭을 사용하게 만들 수 있음
"""
- from 패키지명 import 모듈명 as 별칭
-              import 모듈명 as 별칭
"""
from skn import my_math as qwer

print("qwer.pi:", qwer.pi)
print("qwer.x:", qwer.x)
print("qwer.__z:", qwer.__z)
print("qwer.add(11, 22):", qwer.add(11, 22))

# - from 모듈명 import 함수명/변수명/클래스명: 
#  모듈에서 특정 요소만 가져옴
from skn.my_math import add

print(add(1,2))


"""
# - from 패키지명 import 모듈명: 특정 패키지에서 모듈을 가져옴
# - from 모듈명 import 함수명/변수명/클래스명: 모듈에서 특정 요소만 가져옴
# - from 모듈명 import *: 모듈의 모든 함수,변수,클래스 가져옴(private 제외)
# - 별칭 
#   - import 모듈명 as 별칭: 모듈을 별칭으로 사용
#   - from 패키지명 import 모듈명 as 별칭: 패키지의 모듈을 별칭으로 사용
"""
