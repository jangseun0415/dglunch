import json

import streamlit as st
import streamlit.components.v1 as components


# 브라우저 탭과 화면 너비를 설정해요.
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="💗",
    layout="wide",
)

# 바탕화면을 넓게 사용할 수 있도록 바깥 여백을 줄여요.
st.markdown(
    """
    <style>
        .block-container {
            padding: 1rem 0.5rem;
            max-width: 100%;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# 음식 정보예요. 실제 급식 정보가 있다면 설명을 수정해 주세요.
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

# 파이썬 데이터를 자바스크립트에 전달할 준비를 해요.
menu_json = json.dumps(MENUS, ensure_ascii=False).replace("</", "<\\/")

html = """
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
    :root {
        color-scheme: light;
        --text: #282837;
        --muted: #797988;
    }

    * { box-sizing: border-box; }

    body {
        margin: 0;
        font-family: -apple-system, BlinkMacSystemFont,
            "Apple SD Gothic Neo", "Malgun Gothic", sans-serif;
        color: var(--text);
        -webkit-font-smoothing: antialiased;
    }

    button { font: inherit; }

    button:focus-visible {
        outline: 3px solid #4faaff;
        outline-offset: 5px;
    }

    /* 외부 이미지 없이 그라데이션으로 직접 만든 바탕화면이에요. */
    .desktop {
        position: relative;
        height: 960px;
        overflow: hidden;
        isolation: isolate;
        border-radius: 24px;
        background:
            radial-gradient(ellipse at 15% 12%, #ffd5c6 0%, transparent 44%),
            radial-gradient(ellipse at 88% 15%, #ccbeff 0%, transparent 48%),
            linear-gradient(145deg, #f58fae, #9687df 48%, #426bb5);
    }

    .wallpaper {
        position: absolute;
        inset: 0;
        overflow: hidden;
        pointer-events: none;
        z-index: -1;
    }

    .wave {
        position: absolute;
        width: 150%;
        height: 78%;
        left: -25%;
        border-radius: 48% 52% 0 0;
        box-shadow: 0 -20px 70px rgba(255, 255, 255, .15);
    }

    .wave-one {
        top: 39%;
        transform: rotate(-19deg);
        background: linear-gradient(160deg, #fcb8c2, #b294e6 48%, #6b7ad0);
    }

    .wave-two {
        top: 58%;
        left: -5%;
        transform: rotate(17deg);
        background: linear-gradient(145deg, #a5bdf4, #627fd0 48%, #3c529e);
    }

    .wave-three {
        top: 77%;
        left: -35%;
        transform: rotate(-14deg);
        background: linear-gradient(140deg, #738cd9, #344e99);
    }

    /* 위쪽 메뉴 막대예요. */
    .menu-bar {
        height: 38px;
        display: flex;
        align-items: center;
        gap: 19px;
        padding: 0 20px;
        color: #322b48;
        background: rgba(255, 255, 255, .38);
        backdrop-filter: blur(24px);
        border-bottom: 1px solid rgba(255, 255, 255, .25);
        font-size: 12px;
    }

    .menu-brand { font-weight: 750; }
    .clock { margin-left: auto; }

    /* 바탕화면 앱 바로가기예요. */
    .desktop-shortcut {
        position: absolute;
        top: 65px;
        right: 24px;
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 9px;
        width: 100px;
        padding: 10px 5px;
        border: 1px solid transparent;
        border-radius: 14px;
        color: white;
        background: transparent;
        cursor: pointer;
    }

    .desktop-shortcut:hover {
        border-color: rgba(255, 255, 255, .35);
        background: rgba(255, 255, 255, .15);
    }

    .app-icon {
        display: grid;
        place-items: center;
        width: 58px;
        height: 58px;
        border: 1px solid rgba(255, 255, 255, .65);
        border-radius: 17px;
        background: linear-gradient(145deg, #fff8fb, #ffc8de);
        box-shadow: 0 7px 16px rgba(51, 30, 81, .18);
        font-size: 30px;
    }

    .shortcut-label {
        font-size: 12px;
        font-weight: 600;
        text-shadow: 0 1px 5px rgba(0, 0, 0, .45);
    }

    /* 급식 창을 배치하는 영역이에요. */
    .window-position {
        position: absolute;
        top: 75px;
        bottom: 112px;
        left: 24px;
        right: 145px;
        max-width: 720px;
        margin: 0 auto;
        pointer-events: none;
    }

    .app-window {
        display: flex;
        flex-direction: column;
        height: 100%;
        overflow: hidden;
        border: 1px solid rgba(255, 255, 255, .8);
        border-radius: 20px;
        background: rgba(250, 249, 254, .93);
        backdrop-filter: blur(28px);
        box-shadow: 0 28px 75px rgba(35, 24, 68, .28);
        pointer-events: auto;
        opacity: 0;
        transform: translateY(30px) scale(.94);
        transition:
            opacity 240ms ease,
            transform 320ms cubic-bezier(.2, .8, .2, 1);
    }

    .app-window.visible {
        opacity: 1;
        transform: translateY(0) scale(1);
    }

    [hidden] { display: none !important; }

    .toolbar {
        position: relative;
        display: flex;
        align-items: center;
        gap: 8px;
        flex-shrink: 0;
        min-height: 48px;
        padding: 0 18px;
        border-bottom: 1px solid rgba(0, 0, 0, .06);
        background: rgba(255, 255, 255, .6);
    }

    .dot {
        display: inline-block;
        width: 12px;
        height: 12px;
        border-radius: 50%;
        flex-shrink: 0;
    }

    .yellow { background: #ffbd2e; }
    .green { background: #28c840; }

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

    .toolbar-title {
        margin-left: 9px;
        color: #74717f;
        font-size: 12px;
    }

    .window-content {
        flex: 1;
        min-height: 0;
        overflow-y: auto;
        padding: 26px;
        scrollbar-width: thin;
    }

    .eyebrow {
        margin: 0 0 8px;
        color: #df507e;
        font-size: 11px;
        font-weight: 750;
        letter-spacing: 2px;
    }

    h1 {
        margin: 0;
        font-size: clamp(24px, 4vw, 33px);
        letter-spacing: -1.3px;
    }

    .subtitle {
        margin: 12px 0 7px;
        font-size: 14px;
        font-weight: 650;
    }

    .hint {
        margin: 0 0 22px;
        color: var(--muted);
        font-size: 12px;
        line-height: 1.7;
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
        border: 1px solid white;
        border-radius: 17px;
        background: rgba(255, 255, 255, .85);
        box-shadow: 0 3px 12px rgba(30, 30, 60, .035);
        transition: transform 180ms ease, box-shadow 180ms ease;
    }

    .menu-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 7px 18px rgba(30, 30, 60, .08);
    }

    .food-button {
        display: flex;
        flex: 1;
        min-width: 0;
        align-items: center;
        gap: 13px;
        padding: 0;
        border: none;
        text-align: left;
        color: inherit;
        background: transparent;
        cursor: pointer;
    }

    .food-image {
        width: 58px;
        height: 58px;
        flex-shrink: 0;
        object-fit: cover;
        border-radius: 13px;
        background: #eeeef4;
    }

    .food-name {
        display: block;
        font-size: 14px;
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
        min-width: 62px;
        padding: 10px;
        border: 1px solid #ffe1e9;
        border-radius: 12px;
        color: #c73560;
        background: #fff1f5;
        cursor: pointer;
        transition: transform 160ms ease, background 160ms ease;
    }

    .heart-button:hover { background: #ffe1ec; }
    .heart-button:active { transform: scale(.9); }

    .footer {
        margin: 18px 0 0;
        color: var(--muted);
        font-size: 11px;
        line-height: 1.8;
    }

    /* 화면 하단의 Dock이에요. */
    .dock-position {
        position: absolute;
        bottom: 18px;
        left: 0;
        right: 0;
        display: flex;
        justify-content: center;
        pointer-events: none;
    }

    .dock {
        display: flex;
        align-items: center;
        padding: 10px 18px 7px;
        border: 1px solid rgba(255, 255, 255, .55);
        border-radius: 24px;
        background: rgba(255, 255, 255, .32);
        backdrop-filter: blur(28px);
        box-shadow: 0 12px 35px rgba(30, 29, 70, .2);
        pointer-events: auto;
    }

    .dock-button {
        position: relative;
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 6px;
        padding: 0 6px;
        border: none;
        background: transparent;
        cursor: pointer;
    }

    .dock-button .app-icon {
        width: 54px;
        height: 54px;
        border-radius: 15px;
        transition: transform 220ms cubic-bezier(.2, .8, .2, 1);
    }

    .dock-button:hover .app-icon {
        transform: translateY(-9px) scale(1.1);
    }

    .dock-tooltip {
        position: absolute;
        bottom: calc(100% + 17px);
        padding: 7px 11px;
        border-radius: 9px;
        background: rgba(255, 255, 255, .94);
        color: #35313f;
        font-size: 12px;
        white-space: nowrap;
        opacity: 0;
        transform: translateY(5px);
        transition: opacity 160ms ease, transform 160ms ease;
        pointer-events: none;
    }

    .dock-button:hover .dock-tooltip,
    .dock-button:focus-visible .dock-tooltip {
        opacity: 1;
        transform: translateY(0);
    }

    .running-dot {
        width: 5px;
        height: 5px;
        border-radius: 50%;
        background: #363247;
        opacity: 0;
        transition: opacity 200ms ease;
    }

    .running-dot.active { opacity: 1; }

    /* 음식 상세 창이에요. 하단 닫기 버튼은 없어요. */
    dialog {
        width: min(430px, calc(100% - 30px));
        max-height: calc(100dvh - 40px);
        overflow-y: auto;
        padding: 0;
        border: 1px solid rgba(255, 255, 255, .95);
        border-radius: 21px;
        color: var(--text);
        background: #fcfcfe;
        box-shadow: 0 30px 90px rgba(20, 20, 45, .3);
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
        background: rgba(30, 25, 48, 0);
        backdrop-filter: blur(0);
        transition: background 240ms ease, backdrop-filter 240ms ease;
    }

    dialog.visible::backdrop {
        background: rgba(30, 25, 48, .27);
        backdrop-filter: blur(6px);
    }

    .detail-content { padding: 23px; }

    .detail-image {
        display: block;
        width: 100%;
        height: 210px;
        object-fit: cover;
        border-radius: 15px;
        background: #eeeef3;
    }

    .badge {
        display: inline-block;
        margin-top: 20px;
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

    @media (max-width: 640px) {
        .desktop { border-radius: 16px; }
        .menu-bar { gap: 10px; padding: 0 13px; }
        .menu-extra { display: none; }

        .desktop-shortcut {
            top: 50px;
            right: 14px;
            width: 82px;
        }

        .desktop-shortcut .app-icon {
            width: 45px;
            height: 45px;
            border-radius: 13px;
            font-size: 25px;
        }

        .shortcut-label { font-size: 10px; }

        .window-position {
            top: 160px;
            left: 12px;
            right: 12px;
            bottom: 112px;
        }

        .window-content { padding: 20px 13px; }
        .food-button { gap: 9px; }
        .food-image { width: 47px; height: 47px; }
        .food-name { font-size: 12px; }
        .food-category { font-size: 10px; }
        .heart-button { min-width: 53px; padding: 9px 7px; }
    }

    /* 움직임 줄이기를 설정한 사용자는 애니메이션을 생략해요. */
    @media (prefers-reduced-motion: reduce) {
        *, *::backdrop {
            transition: none !important;
        }
    }
</style>
</head>

<body>
<div class="desktop">
    <div class="wallpaper" aria-hidden="true">
        <div class="wave wave-one"></div>
        <div class="wave wave-two"></div>
        <div class="wave wave-three"></div>
    </div>

    <header class="menu-bar">
        <span aria-hidden="true">💗</span>
        <span class="menu-brand">두근두근 급식실</span>
        <span class="menu-extra">오늘의 점심</span>
        <time id="clock" class="clock"></time>
    </header>

    <!-- 한 번만 클릭해도 급식 앱을 열 수 있어요. -->
    <button id="desktop-shortcut" class="desktop-shortcut"
            aria-label="두근두근 급식실 열기"
            aria-controls="lunch-window">
        <span class="app-icon" aria-hidden="true">🍽️</span>
        <span class="shortcut-label">두근두근 급식실</span>
    </button>

    <div class="window-position">
        <section id="lunch-window" class="app-window"
                 aria-labelledby="app-title" hidden>
            <header class="toolbar">
                <button id="close-app" class="close-dot"
                        aria-label="오늘의 급식 창 닫기" title="창 닫기">×</button>
                <span class="dot yellow" aria-hidden="true"></span>
                <span class="dot green" aria-hidden="true"></span>
                <span class="toolbar-title">오늘의 급식</span>
            </header>

            <main class="window-content">
                <p class="eyebrow">TODAY’S LUNCH</p>
                <h1 id="app-title">두근두근 급식실 💗</h1>
                <p class="subtitle">12월 3일(목) · 점심</p>
                <p class="hint">
                    음식 사진이나 이름을 눌러 자세히 알아보세요.<br>
                    마음에 드는 메뉴에는 하트를!
                </p>

                <div id="menu-list" class="menu-list"></div>

                <p class="footer">
                    하트는 여러 번 누를 수 있어요.<br>
                    하트 수는 현재 브라우저 탭에 저장되며
                    다른 사용자와 공유되지 않아요.
                </p>
            </main>
        </section>
    </div>

    <!-- 앱을 닫아도 Dock은 계속 표시돼요. -->
    <div class="dock-position">
        <nav class="dock" aria-label="앱 Dock">
            <button id="dock-launch" class="dock-button"
                    aria-label="두근두근 급식실 열기"
                    aria-controls="lunch-window">
                <span class="dock-tooltip">두근두근 급식실</span>
                <span class="app-icon" aria-hidden="true">🍽️</span>
                <span id="running-dot" class="running-dot"
                      aria-hidden="true"></span>
            </button>
        </nav>
    </div>

    <dialog id="food-dialog" aria-labelledby="detail-name"
            aria-describedby="detail-description">
        <div class="toolbar">
            <button id="close-detail" class="close-dot"
                    aria-label="음식 정보 창 닫기" title="닫기">×</button>
            <span class="dot yellow" aria-hidden="true"></span>
            <span class="dot green" aria-hidden="true"></span>
            <span class="toolbar-title">음식 정보</span>
        </div>

        <div class="detail-content">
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
</div>

<script>
    const menus = __MENU_DATA__;
    const storageKey = "dugeun-lunch-hearts-v1";
    const reduceMotion = window.matchMedia(
        "(prefers-reduced-motion: reduce)"
    );

    const appWindow = document.getElementById("lunch-window");
    const shortcut = document.getElementById("desktop-shortcut");
    const dockLaunch = document.getElementById("dock-launch");
    const runningDot = document.getElementById("running-dot");
    const closeAppButton = document.getElementById("close-app");
    const dialog = document.getElementById("food-dialog");

    let appCloseTimer = null;
    let appOpener = shortcut;
    let detailClosing = false;
    let detailTrigger = null;
    let counts = {};

    // 현재 기기 시간을 위쪽 메뉴 막대에 표시해요.
    function updateClock() {
        document.getElementById("clock").textContent =
            new Date().toLocaleTimeString("ko-KR", {
                hour: "2-digit",
                minute: "2-digit"
            });
    }

    updateClock();
    window.setInterval(updateClock, 1000);

    // 앱 실행 상태를 Dock과 바로가기에 반영해요.
    function setRunning(isRunning) {
        runningDot.classList.toggle("active", isRunning);
        shortcut.setAttribute("aria-expanded", String(isRunning));
        dockLaunch.setAttribute("aria-expanded", String(isRunning));
    }

    // 바탕화면이나 Dock에서 앱을 열어요.
    function openApp(trigger, moveFocus = true) {
        if (trigger) appOpener = trigger;

        // 닫히는 도중 다시 눌렀을 때 닫기 예약을 취소해요.
        if (appCloseTimer !== null) {
            window.clearTimeout(appCloseTimer);
            appCloseTimer = null;
        }

        appWindow.hidden = false;
        appWindow.inert = false;

        // 시작 상태를 계산한 뒤 열기 애니메이션을 적용해요.
        void appWindow.offsetWidth;
        appWindow.classList.add("visible");
        setRunning(true);

        if (moveFocus) {
            closeAppButton.focus({preventScroll: true});
        }
    }

    // 급식 창만 닫고 바탕화면과 Dock은 남겨 둬요.
    function closeApp() {
        if (appWindow.hidden || appCloseTimer !== null) return;

        appOpener.focus({preventScroll: true});
        appWindow.inert = true;
        appWindow.classList.remove("visible");
        setRunning(false);

        appCloseTimer = window.setTimeout(() => {
            appWindow.hidden = true;
            appCloseTimer = null;
        }, reduceMotion.matches ? 0 : 340);
    }

    shortcut.addEventListener("click", () => openApp(shortcut));
    dockLaunch.addEventListener("click", () => openApp(dockLaunch));
    closeAppButton.addEventListener("click", closeApp);

    // 하트 수를 현재 탭의 저장소에서 불러와요.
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
            // 저장이 차단된 환경에서는 현재 화면에서만 유지해요.
        }
    }

    // 음식 사진과 설명을 넣고 상세 창을 열어요.
    function openFood(menu, trigger) {
        if (dialog.open || detailClosing) return;

        detailTrigger = trigger;

        const image = document.getElementById("detail-image");
        image.src = menu.image;
        image.alt = menu.name;

        document.getElementById("detail-name").textContent = menu.name;
        document.getElementById("detail-category").textContent =
            menu.category;
        document.getElementById("detail-description").textContent =
            menu.description;

        dialog.showModal();

        void dialog.offsetWidth;
        dialog.classList.add("visible");
    }

    // 상세 창도 퇴장 애니메이션이 끝난 뒤 닫아요.
    function closeFood() {
        if (!dialog.open || detailClosing) return;

        detailClosing = true;
        dialog.classList.remove("visible");

        window.setTimeout(() => {
            dialog.close();
            detailClosing = false;

            if (detailTrigger && !appWindow.hidden) {
                detailTrigger.focus({preventScroll: true});
            }
        }, reduceMotion.matches ? 0 : 340);
    }

    document.getElementById("close-detail").addEventListener(
        "click",
        closeFood
    );

    // Esc 키로 상세 창을 닫아요.
    dialog.addEventListener("cancel", (event) => {
        event.preventDefault();
        closeFood();
    });

    // 상세 창 바깥을 눌러도 닫을 수 있어요.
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

    // 처음 접속하면 급식 창을 열어 둬요.
    // 닫은 후에는 바탕화면 바로가기 또는 Dock에서 다시 열 수 있어요.
    openApp(shortcut, false);
</script>
</body>
</html>
"""

# 음식 정보를 HTML 화면에 넣어요.
html = html.replace("__MENU_DATA__", menu_json)

# 바탕화면 전체를 Streamlit 안에 표시해요.
components.html(
    html,
    height=980,
    scrolling=False,
)
