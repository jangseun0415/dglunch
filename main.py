import streamlit as st

# 브라우저 탭의 제목과 아이콘을 설정해요.
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="💗",
    layout="centered",
)

# 메뉴 이름과 그림 주소를 함께 저장해요.
MENUS = [
    {
        "name": "친환경잡곡밥",
        "image": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    },
    {
        "name": "꿀호떡",
        "image": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    },
    {
        "name": "설렁탕",
        "image": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    },
    {
        "name": "고등어무조림",
        "image": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    },
    {
        "name": "시금치나물",
        "image": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    },
    {
        "name": "미트볼데리야끼볶음",
        "image": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    },
    {
        "name": "배추김치",
        "image": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
    },
]

# 세션 상태는 버튼을 눌러 화면이 다시 실행되어도 값을 기억해요.
# 처음 접속했을 때 모든 메뉴의 하트 수를 0으로 만들어요.
if "heart_counts" not in st.session_state:
    st.session_state["heart_counts"] = {
        menu["name"]: 0 for menu in MENUS
    }


# 버튼을 누르면 해당 메뉴의 하트 수를 1 올려요.
def add_heart(menu_name):
    st.session_state["heart_counts"][menu_name] += 1


# 제목과 날짜를 표시해요.
st.title("두근두근 급식실")
st.subheader("🍽️ 12월 3일(목) 점심")
st.write("마음에 드는 메뉴의 하트를 눌러 주세요!")
st.divider()

# 메뉴마다 그림, 이름, 하트 버튼을 한 줄에 배치해요.
for index, menu in enumerate(MENUS):
    menu_name = menu["name"]

    # 왼쪽부터 그림, 메뉴 이름, 하트 버튼 순서예요.
    image_column, menu_column, heart_column = st.columns(
        [1, 3, 1],
        vertical_alignment="center",
    )

    with image_column:
        # 인터넷 주소에 있는 메뉴 그림을 표시해요.
        st.image(menu["image"], use_container_width=True)

    with menu_column:
        st.write(menu_name)

    with heart_column:
        count = st.session_state["heart_counts"][menu_name]

        # 메뉴마다 서로 다른 키를 지정해 버튼을 구분해요.
        # 버튼을 누르면 add_heart 함수에 메뉴 이름을 전달해요.
        st.button(
            label=f"❤️ {count}",
            key=f"heart_button_{index}",
            on_click=add_heart,
            args=(menu_name,),
            use_container_width=True,
        )

    st.divider()

st.caption(
    "하트는 여러 번 누를 수 있어요. "
    "하트 수는 다른 사용자와 공유되지 않으며, "
    "새로고침하거나 접속이 종료되면 초기화될 수 있어요."
)
