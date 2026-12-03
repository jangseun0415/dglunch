import json

import streamlit as st
import streamlit.components.v1 as components


# 브라우저 탭의 제목과 아이콘을 설정해요.
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="💗",
    layout="centered",
)

# 음식 이름, 그림, 설명을 저장해요.
# 설명은 일반적인 소개이며 실제 급식 정보와 다를 수 있어요.
MENUS = [
    {
        "name": "친환경잡곡밥",
        "image": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
        "description": "여러 종류의 곡물을 함께 지은 밥이에요. 다양한 반찬과 함께 즐겨 보세요.",
        "category": "밥",
    },
    {
        "name": "꿀호떡",
        "image": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
        "description": "달콤한 속을 넣어 만든 호떡이에요. 식사에 달콤함을 더해 주는 메뉴예요.",
        "category": "간식",
    },
    {
        "name": "설렁탕",
        "image": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
        "description": "소뼈와 고기 등을 오래 끓여 만드는 국물 요리예요. 밥과 함께 먹기 좋아요.",
        "category": "국·탕",
    },
    {
        "name": "고등어무조림",
        "image": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
        "description": "고등어와 무를 양념에 함께 조린 음식이에요. 부드러운 무와 생선을 함께 맛볼 수 있어요.",
        "category": "생선 반찬",
    },
    {
        "name": "시금치나물",
        "image": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
        "description": "시금치를 데쳐 양념에 무친 나물이에요. 다른 메뉴와 곁들여 먹기 좋은 채소 반찬이에요.",
        "category": "채소 반찬",
    },
    {
        "name": "미트볼데리야끼볶음",
        "image": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
        "description": "미트볼에 달콤하고 짭짤한 데리야끼 소스를 더한 볶음 요리예요.",
        "category": "고기 반찬",
    },
    {
        "name": "배추김치",
        "image": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
        "description": "배추를 양념해 발효시킨 김치예요. 밥이나 국과 함께 즐기는 대표적인 반찬이에요.",
        "category": "김치",
    },
]

# 파이썬의 음식 정보를 자바스크립트에서 사용할 수 있게 바꿔요.
menu_json = json.dumps(MENUS, ensure_ascii=False).replace("</", "<\\/")

# HTML은 화면 구조, CSS는 디자인, 자바스크립트는 클릭 동작을 담당해요.
html = """
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<style>
    :root {
        color-scheme: light;
        --text: #25252b;
        --muted: #777780;
        --pink: #ed587f;
    }

    * { box-sizing: border-box; }

    body {
        margin: 0;
        padding: 12px 6px 24px;
        color: var(--text);
        background: transparent;
        font-family: -apple-system, BlinkMacSystemFont,
            "Apple SD Gothic Neo", "Malgun Gothic", sans-serif;
        -webkit-font-smoothing: antialiased;
    }

    button { font: inherit; }

    button:focus-visible {
        outline: 3px solid #83baff;
        outline-offset: 4px;
    }

    /* macOS처럼 둥근 모서리와 은은한 그림자를 넣어요. */
    .window {
        overflow: hidden;
        border: 1px solid rgba(255, 255, 255, .9);
        border-radius: 24px;
        background: linear-gradient(145deg, #fff8fa, #f0f3fb);
        box-shadow:
            0 16px 38px rgba(45, 42, 72, .10),
            inset 0 0 0 1px rgba(100, 100, 120, .06);
    }

    .toolbar {
        display: flex;
        align-items: center;
        gap: 8px;
        padding: 19px 22px;
        border-bottom: 1px solid rgba(0, 0, 0, .05);
        background: rgba(255, 255, 255, .6);
    }

    .dot {
        width: 12px;
        height: 12px;
        border-radius: 50%;
    }

    .red { background: #ff6058; }
    .yellow { background: #ffbd2e; }
    .green { background: #28c840; }

    .toolbar-title {
        margin-left: 8px;
        font-size: 12px;
        color: var(--muted);
    }

    main { padding: 27px 24px 24px; }

    .eyebrow {
        margin: 0 0 9px;
        color: var(--pink);
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 2px;
    }

    h1 {
        margin: 0;
        font-size: clamp(25px, 5vw, 34px);
        letter-spacing: -1.4px;
    }

    .subtitle {
        margin: 12px 0 6px;
        font-size: 15px;
        font-weight: 600;
    }

    .hint {
        margin: 0 0 24px;
        color: var(--muted);
        font-size: 13px;
        line-height: 1.6;
    }

    .menu-list {
        display: flex;
        flex-direction: column;
        gap: 10px;
    }

    .menu-card {
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 10px 12px;
        border: 1px solid rgba(255, 255, 255, .9);
        border-radius: 18px;
        background: rgba(255, 255, 255, .82);
        box-shadow: 0 3px 12px rgba(30, 30, 60, .035);
        transition: transform 200ms ease, box-shadow 200ms ease;
    }

    .menu-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(30, 30, 60, .08);
    }

    .food-button {
        display: flex;
        flex: 1;
        min-width: 0;
        align-items: center;
        gap: 15px;
        padding: 0;
        border: none;
        text-align: left;
        color: inherit;
        background: transparent;
        cursor: pointer;
    }

    .food-image {
        width: 64px;
        height: 64px;
        flex-shrink: 0;
        object-fit: cover;
        border-radius: 14px;
        background: #f0f0f4;
    }

    .food-name {
        display: block;
        font-size: 15px;
        font-weight: 650;
        word-break: keep-all;
    }

    .food-category {
        display: block;
        margin-top: 6px;
        color: var(--muted);
        font-size: 11px;
    }

    .heart-button {
        flex-shrink: 0;
        min-width: 65px;
        padding: 10px 11px;
        border: 1px solid #ffe1e9;
        border-radius: 13px;
        color: #c73560;
        background: #fff1f5;
        cursor: pointer;
        transition: transform 160ms ease, background 160ms ease;
    }

    .heart-button:hover { background: #ffe3ed; }
    .heart-button:active { transform: scale(.92); }

    .footer {
        margin: 19px 0 0;
        font-size: 11px;
        line-height: 1.8;
        color: var(--muted);
    }

    /* 투명도와 크기를 함께 바꿔 부드럽게 열고 닫아요. */
    dialog {
        width: min(440px, calc(100% - 32px));
        max-height: calc(100dvh - 32px);
        padding: 0;
        overflow-y: auto;
        border: 1px solid rgba(255, 255, 255, .95);
        border-radius: 23px;
        color: var(--text);
        background: #fcfcfe;
        box-shadow: 0 30px 90px rgba(20, 20, 45, .25);
        opacity: 0;
        transform: translateY(18px) scale(.94);
        transition:
            opacity 240ms ease,
            transform 320ms cubic-bezier(.2, .8, .2, 1);
    }

    dialog.visible {
        opacity: 1;
        transform: translateY(0) scale(1);
    }

    dialog::backdrop {
        background: rgba(30, 30, 48, 0);
        backdrop-filter: blur(0);
        transition: background 240ms ease, backdrop-filter 240ms ease;
    }

    dialog.visible::backdrop {
        background: rgba(30, 30, 48, .27);
        backdrop-filter: blur(6px);
    }

    .dialog-toolbar {
        display: flex;
        align-items: center;
        gap: 8px;
        padding: 16px 18px;
        border-bottom: 1px solid #ededf2;
    }

    /* 왼쪽 위 빨간 버튼으로 상세 창을 닫을 수 있어요. */
    .close-dot {
        display: grid;
        place-items: center;
        width: 16px;
        height: 16px;
        padding: 0;
        border: none;
        border-radius: 50%;
        background: #ff6058;
        color: #7b170f;
        cursor: pointer;
        font-size: 12px;
        line-height: 1;
    }

    .dialog-label {
        margin-left: 7px;
        color: var(--muted);
        font-size: 12px;
    }

    .dialog-content { padding: 24px; }

    .detail-image {
        display: block;
        width: 100%;
        height: 210px;
        object-fit: cover;
        border-radius: 16px;
        background: #eeeef3;
    }

    .badge {
        display: inline-block;
        margin-top: 21px;
        padding: 5px 10px;
        border-radius: 8px;
        color: #b84066;
        background: #ffeaf1;
        font-size: 12px;
    }

    h2 {
        margin: 12px 0;
        font-size: 25px;
        letter-spacing: -.8px;
    }

    .description {
        margin: 0;
        color: #5f5f69;
        font-size: 14px;
        line-height: 1.85;
        word-break: keep-all;
    }

    .notice {
        margin-top: 19px;
        padding: 13px;
        border-radius: 12px;
        color: #777780;
        background: #f0f0f5;
        font-size: 11px;
        line-height: 1.7;
    }

    @media (max-width: 420px) {
        main { padding: 23px 14px; }
        .food-button { gap: 10px; }
        .food-image { width: 52px; height: 52px; }
        .food-name { font-size: 13px; }
        .heart-button { min-width: 56px; padding: 9px; }
    }

    /* 기기의 '움직임 줄이기' 설정도 존중해요. */
    @media (prefers-reduced-motion: reduce) {
        *, *::backdrop {
            transition: none !important;
        }
    }
</style>
</head>

<body>
<section class="window">
    <header class="toolbar">
        <span class="dot red" aria-hidden="true"></span>
        <span class="dot yellow" aria-hidden="true"></span>
        <span class="dot green" aria-hidden="true"></span>
        <span class="toolbar-title">오늘의 급식</span>
    </header>

    <main>
        <p class="eyebrow">TODAY’S LUNCH</p>
        <h1>두근두근 급식실 💗</h1>
        <p class="subtitle">12월 3일(목) · 점심</p>
        <p class="hint">
            음식 사진이나 이름을 눌러 자세히 알아보세요.
            마음에 드는 메뉴에는 하트를!
        </p>

        <div id="menu-list" class="menu-list"></div>

        <p class="footer">
            하트는 여러 번 누를 수 있어요.<br>
            하트 수는 현재 브라우저 탭에서만 저장되며,
            다른 사용자와 공유되지 않아요.
        </p>
    </main>
</section>

<!-- 하단 닫기 버튼은 제거하고 위쪽 빨간 버튼만 남겼어요. -->
<dialog id="food-dialog" aria-labelledby="detail-name"
        aria-describedby="detail-description">
    <div class="dialog-toolbar">
        <button id="close-dot" class="close-dot"
                aria-label="상세 창 닫기" title="닫기">×</button>
        <span class="dot yellow" aria-hidden="true"></span>
        <span class="dot green" aria-hidden="true"></span>
        <span class="dialog-label">음식 정보</span>
    </div>

    <div class="dialog-content">
        <img id="detail-image" class="detail-image" alt="">
        <span id="detail-category" class="badge"></span>
        <h2 id="detail-name"></h2>
        <p id="detail-description" class="description"></p>

        <div class="notice">
            일반적인 음식 소개입니다. 실제 재료·영양·알레르기 정보는
            학교의 공식 급식 안내를 확인해 주세요.
        </div>
    </div>
</dialog>

<script>
    const menus = __MENU_DATA__;
    const storageKey = "dugeun-lunch-hearts-v1";
    const dialog = document.getElementById("food-dialog");
    const reduceMotion = window.matchMedia(
        "(prefers-reduced-motion: reduce)"
    );

    let counts = {};
    let isClosing = false;
    let lastTrigger = null;

    // 현재 탭에 저장된 하트 수를 불러와요.
    try {
        const saved = JSON.parse(
            sessionStorage.getItem(storageKey) || "{}"
        );

        if (saved && typeof saved === "object" && !Array.isArray(saved)) {
            counts = saved;
        }
    } catch (error) {
        counts = {};
    }

    function saveCounts() {
        try {
            sessionStorage.setItem(storageKey, JSON.stringify(counts));
        } catch (error) {
            // 저장소 사용이 막혀 있으면 현재 화면에서만 유지해요.
        }
    }

    // 선택한 음식 정보를 넣고 창을 열어요.
    function openFood(menu, trigger) {
        if (dialog.open || isClosing) return;

        lastTrigger = trigger;

        const image = document.getElementById("detail-image");
        image.src = menu.image;
        image.alt = menu.name;

        document.getElementById("detail-name").textContent = menu.name;
        document.getElementById("detail-category").textContent =
            menu.category;
        document.getElementById("detail-description").textContent =
            menu.description;

        dialog.showModal();

        // 처음 상태를 계산한 다음 애니메이션을 시작해요.
        void dialog.offsetWidth;
        dialog.classList.add("visible");
    }

    // 퇴장 애니메이션이 끝난 다음 창을 닫아요.
    function closeFood() {
        if (!dialog.open || isClosing) return;

        isClosing = true;
        dialog.classList.remove("visible");

        window.setTimeout(() => {
            dialog.close();
            isClosing = false;

            // 창을 열었던 음식 버튼으로 초점을 되돌려요.
            if (lastTrigger) lastTrigger.focus();
        }, reduceMotion.matches ? 0 : 340);
    }

    // 위쪽 빨간 버튼을 누르면 닫아요.
    document.getElementById("close-dot").addEventListener(
        "click",
        closeFood
    );

    // Esc 키로 닫을 때도 애니메이션을 적용해요.
    dialog.addEventListener("cancel", (event) => {
        event.preventDefault();
        closeFood();
    });

    // 상세 창 바깥 배경을 누르면 닫아요.
    dialog.addEventListener("click", (event) => {
        if (event.target !== dialog) return;

        const rect = dialog.getBoundingClientRect();
        const outside =
            event.clientX < rect.left ||
            event.clientX > rect.right ||
            event.clientY < rect.top ||
            event.clientY > rect.bottom;

        if (outside) closeFood();
    });

    // 메뉴 카드와 하트 버튼을 만들어요.
    const list = document.getElementById("menu-list");

    menus.forEach((menu) => {
        if (
            !Number.isSafeInteger(counts[menu.name]) ||
            counts[menu.name] < 0
        ) {
            counts[menu.name] = 0;
        }

        const card = document.createElement("div");
        card.className = "menu-card";

        const foodButton = document.createElement("button");
        foodButton.className = "food-button";
        foodButton.setAttribute(
            "aria-label",
            menu.name + " 정보 보기"
        );
        foodButton.setAttribute("aria-haspopup", "dialog");

        const image = document.createElement("img");
        image.className = "food-image";
        image.src = menu.image;
        image.alt = "";
        image.loading = "lazy";

        const text = document.createElement("span");

        const name = document.createElement("span");
        name.className = "food-name";
        name.textContent = menu.name;

        const category = document.createElement("span");
        category.className = "food-category";
        category.textContent = menu.category + " · 자세히 보기";

        text.append(name, category);
        foodButton.append(image, text);

        foodButton.addEventListener("click", () => {
            openFood(menu, foodButton);
        });

        const heartButton = document.createElement("button");
        heartButton.className = "heart-button";

        // 하트 버튼에 최신 숫자를 표시해요.
        function updateHeart() {
            heartButton.textContent = "❤️ " + counts[menu.name];
            heartButton.setAttribute(
                "aria-label",
                menu.name + " 하트 추가, 현재 " +
                counts[menu.name] + "개"
            );
        }

        updateHeart();

        heartButton.addEventListener("click", () => {
            counts[menu.name] += 1;
            updateHeart();
            saveCounts();
        });

        card.append(foodButton, heartButton);
        list.append(card);
    });
</script>
</body>
</html>
"""

# 준비한 음식 정보를 화면 코드에 넣어요.
html = html.replace("__MENU_DATA__", menu_json)

# HTML 화면을 Streamlit 앱 안에 표시해요.
components.html(
    html,
    height=1120,
    scrolling=True,
)
