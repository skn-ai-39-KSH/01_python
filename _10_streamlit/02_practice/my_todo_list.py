# streamlit, 파일 입출력 등을 이용해서
# Todo List 바이브 코딩 해보기

# - 입력된 내용(할 일 목록)을 파일에 저장
# - 서버를 켤 때 "할 일 목록"이 저장된 파일을 다시 읽어옴

import json
import uuid
from datetime import datetime
from pathlib import Path

import streamlit as st

# 저장 파일 경로: 스크립트와 같은 폴더의 todos.json (어디서 실행해도 같은 파일 사용)
DATA_FILE = Path(__file__).parent / "todos.json"


# ------------------------------------------------------------------
# 파일 입출력 함수
# ------------------------------------------------------------------
def load_todos():
    """todos.json 파일을 읽어서 (할 일 리스트, 경고 메시지)를 돌려준다."""
    # 파일이 없으면 → 빈 리스트로 시작
    if not DATA_FILE.exists():
        return [], None

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError:
        # 파일 내용이 깨져 있으면 → 빈 리스트 + 경고 메시지
        return [], "저장 파일(todos.json)이 손상되어 빈 목록으로 시작합니다."

    # JSON 형식은 맞지만 리스트가 아닌 경우도 안전하게 처리
    if not isinstance(data, list):
        return [], "저장 파일의 형식이 올바르지 않아 빈 목록으로 시작합니다."
    return data, None


def save_todos(todos):
    """할 일 리스트를 todos.json 파일에 저장한다. (한글이 깨지지 않게 저장)"""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)


# ------------------------------------------------------------------
# 할 일 조작 함수 (변경 후 항상 즉시 파일에 저장)
# ------------------------------------------------------------------
def add_todo(task):
    """새 할 일을 목록에 추가하고 저장한다."""
    st.session_state.todos.append(
        {
            "id": str(uuid.uuid4()),
            "task": task,
            "done": False,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        }
    )
    save_todos(st.session_state.todos)


def set_done(todo_id, done):
    """id에 해당하는 할 일의 완료 여부를 바꾸고 저장한다."""
    for todo in st.session_state.todos:
        if todo["id"] == todo_id:
            todo["done"] = done
            break
    save_todos(st.session_state.todos)


def delete_todo(todo_id):
    """id에 해당하는 할 일을 삭제하고 저장한다."""
    st.session_state.todos = [t for t in st.session_state.todos if t["id"] != todo_id]
    save_todos(st.session_state.todos)


def delete_completed():
    """완료된 할 일을 모두 삭제하고 저장한다."""
    st.session_state.todos = [t for t in st.session_state.todos if not t["done"]]
    save_todos(st.session_state.todos)


# ------------------------------------------------------------------
# 앱 시작: 최초 실행 시에만 파일을 읽어 session_state에 넣기
# ------------------------------------------------------------------
st.set_page_config(page_title="My Todo List", page_icon="✅", layout="centered")

if "todos" not in st.session_state:
    todos, load_warning = load_todos()
    st.session_state.todos = todos
    st.session_state.load_warning = load_warning

# 파일 손상 경고가 있으면 표시
if st.session_state.load_warning:
    st.warning(st.session_state.load_warning, icon="⚠️")


# ------------------------------------------------------------------
# 상단: 제목 + 오늘 날짜
# ------------------------------------------------------------------
WEEKDAYS = ["월", "화", "수", "목", "금", "토", "일"]
today = datetime.now()
st.title("✅ My Todo List")
st.caption(f"{today:%Y년 %m월 %d일} ({WEEKDAYS[today.weekday()]})")


# ------------------------------------------------------------------
# 할 일 추가 (form → Enter로도 제출, 제출 후 입력창 자동 비움)
# ------------------------------------------------------------------
with st.form("add_form", clear_on_submit=True, border=False):
    col_input, col_btn = st.columns([5, 1], vertical_alignment="bottom")
    new_task = col_input.text_input(
        "새 할 일", placeholder="할 일을 입력하고 Enter", label_visibility="collapsed"
    )
    submitted = col_btn.form_submit_button("추가", use_container_width=True)

if submitted:
    if new_task.strip():
        add_todo(new_task.strip())
    else:
        st.warning("할 일 내용을 입력해 주세요.")


# ------------------------------------------------------------------
# 진행률
# ------------------------------------------------------------------
todos = st.session_state.todos
total = len(todos)
done_count = sum(1 for t in todos if t["done"])

st.write(f"완료 **{done_count}** / 전체 **{total}**")
st.progress(done_count / total if total else 0.0)


# ------------------------------------------------------------------
# 필터 + 완료 항목 일괄 삭제
# ------------------------------------------------------------------
col_filter, col_clear = st.columns([3, 2], vertical_alignment="center")
filter_option = col_filter.radio(
    "필터", ["전체", "진행 중", "완료"], horizontal=True, label_visibility="collapsed"
)
if col_clear.button(
    "완료 항목 모두 삭제", disabled=done_count == 0, use_container_width=True
):
    delete_completed()
    st.rerun()

# 선택한 필터에 맞는 항목만 골라내기
if filter_option == "진행 중":
    visible = [t for t in todos if not t["done"]]
elif filter_option == "완료":
    visible = [t for t in todos if t["done"]]
else:
    visible = todos


# ------------------------------------------------------------------
# 할 일 목록
# ------------------------------------------------------------------
with st.container(border=True):
    if not visible:
        st.write("할 일이 없습니다 🎉")

    for todo in visible:
        todo_id = todo["id"]
        col_check, col_text, col_del = st.columns(
            [0.6, 8, 1], vertical_alignment="center"
        )

        # 완료 체크박스: 값이 바뀌면 저장 후 화면 갱신
        checked = col_check.checkbox(
            "완료",
            value=todo["done"],
            key=f"done_{todo_id}",
            label_visibility="collapsed",
        )
        if checked != todo["done"]:
            set_done(todo_id, checked)
            st.rerun()

        # 할 일 내용 + 등록 날짜 (완료 시 취소선 + 흐린 색)
        if todo["done"]:
            col_text.markdown(f":gray[~~{todo['task']}~~]")
        else:
            col_text.markdown(todo["task"])
        col_text.caption(todo["created_at"])

        # 삭제 버튼
        if col_del.button("🗑", key=f"del_{todo_id}", help="삭제"):
            delete_todo(todo_id)
            st.rerun()
