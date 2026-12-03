import streamlit as st

# 브라우저 탭의 제목과 아이콘을 설정해요.
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="💗",
    layout="centered",
)

# 점심 메뉴를 리스트에 저장해요.
MENUS = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치",
]

# 세션 상태는 버튼을 눌러 화면이 다시 실행되어도 값을 기억해요.
# 처음 접속했을 때만 모든 메뉴의 하트 수를 0으로 만들어요.
if "heart_counts" not in st.session_state:
    st.session_state["heart_counts"] = {
        menu: 0 for menu in MENUS
    }


# 하트 버튼을 누르면 해당 메뉴의 하트 수를 1 올려요.
def add_heart(menu):
    st.session_state["heart_counts"][menu] += 1


# 화면에 제목과 안내 문구를 표시해요.
st.title("두근두근 급식실")
st.subheader("🍽️ 12월 3일(목) 점심")
st.write("마음에 드는 메뉴의 하트를 눌러 주세요!")
st.divider()

# 메뉴마다 한 줄씩 이름과 하트 버튼을 표시해요.
for index, menu in enumerate(MENUS):
    # 왼쪽에는 메뉴, 오른쪽에는 버튼을 배치해요.
    menu_column, heart_column = st.columns(
        [3, 1],
        vertical_alignment="center",
    )

    with menu_column:
        st.write(menu)

    with heart_column:
        count = st.session_state["heart_counts"][menu]

        st.button(
            label=f"❤️ {count}",
            key=f"heart_button_{index}",
            on_click=add_heart,
            args=(menu,),
            use_container_width=True,
        )

st.divider()
st.caption(
    "하트는 여러 번 누를 수 있어요. "
    "하트 수는 다른 사용자와 공유되지 않으며, "
    "새로고침하거나 접속이 종료되면 초기화될 수 있어요."
)
