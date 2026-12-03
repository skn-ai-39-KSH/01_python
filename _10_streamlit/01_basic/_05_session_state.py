"""
Streamlit은 화면에서 버튼 클릭 같은 상호작용이 발생하면
코드(스크립트)를 처음부터 끝까지 다시 실행한다.

그래서 count 같은 일반 변수는
상호작용 발생 시 마다 매번 다시 0으로 초기화되는 문제가 있다.
"""


import streamlit as st

st.title("Sesstion State")

st.header("Click Counter")

# 클릭된 횟수를  저장할 변수
count: int = 0

# button: 처음에는 False, 클릭되면 True
btn_state = st.button('눌러줭!!!')

if btn_state:
    count += 1

st.write("클릭 횟수:", count)

st.header("Session State를 이용한 Counter", divider="rainbow")

"""
* Session_State
    - 서버 컴퓨터 메모리 영역에 만들어지는 사용자별 객체(저장) 공간
"""

# 서버 컴퓨터 사용자별 저장 공간인 session_state에
# "count"라는 변수가 없을 경우
if "count" not in st.session_state:
    st.session_state["count"] = 0 # 0으로 초기화
    print("session_state['count'] 0으로 초기화")

btn_state2 = st.button('절대 누르지 마시오')
if btn_state2: # 클릭 되었을 때
    st.session_state["count"] += 1

st.write("클릭한 횟수: ", st.session_state["count"])

if st.button("리셋"):
    st.session_state['count'] = 0
    st.rerun()


