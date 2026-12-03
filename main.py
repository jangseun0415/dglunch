import json

import streamlit as st
import streamlit.components.v1 as components


# 스트림릿 화면을 넓게 설정해요.
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🍽️",
    layout="wide",
)

# 바탕화면 주변의 여백을 줄여요.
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

# 두 앱에서 함께 사용할 음식 정보예요.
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
        "description": "달콤한 속을 넣어 만든 호떡이에요.",
        "category": "간식",
    },
    {
        "name": "설렁탕",
        "image": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
        "description": "소뼈와 고기 등을 오래 끓여 만드는 국물 요리예요.",
        "category": "국·탕",
    },
    {
        "name": "고등어무조림",
        "image": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
        "description": "고등어와 무를 양념에 함께 조린 음식이에요.",
        "category": "생선 반찬",
    },
    {
        "name": "시금치나물",
        "image": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
        "description": "시금치를 데쳐 양념에 무친 나물이에요.",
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
        "description": "배추를 양념해 발효시킨 김치예요.",
        "category": "김치",
    },
]

# 파이썬 데이터를 자바스크립트에서 읽을 수 있게 바꿔요.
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
        --text: #292936;
        --muted: #797987;
    }

    * { box-sizing: border-box; }
    [hidden] { display: none !important; }

    body {
        margin: 0;
        color: var(--text);
        font-family: -apple-system, BlinkMacSystemFont,
            "Apple SD Gothic Neo", "Malgun Gothic", sans-serif;
        -webkit-font-smoothing: antialiased;
    }

    button { font: inherit; }
    button:focus-visible {
        outline: 3px solid #409aff;
        outline-offset: 3px;
    }

    /* CSS 그라데이션으로 직접 만든 바탕화면이에요. */
    .desktop {
        position: relative;
        height: 960px;
        overflow: hidden;
        isolation: isolate;
        border-radius: 22px;
        background:
            radial-gradient(ellipse at 12% 10%, #ffd9c8, transparent 45%),
            radial-gradient(ellipse at 90% 10%, #d6c5ff, transparent 48%),
            linear-gradient(145deg, #f59bb6, #9788dc 48%, #456ab0);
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
        box-shadow: 0 -20px 70px #ffffff26;
    }

    .wave.one {
        top: 39%;
        transform: rotate(-19deg);
        background: linear-gradient(160deg, #fcb8c2, #b294e6, #6b7ad0);
    }

    .wave.two {
        top: 58%;
        left: -5%;
        transform: rotate(17deg);
        background: linear-gradient(145deg, #a5bdf4, #627fd0, #3c529e);
    }

    .wave.three {
        top: 77%;
        left: -35%;
        transform: rotate(-14deg);
        background: linear-gradient(140deg, #738cd9, #344e99);
    }

    /* Finder 느낌의 메뉴바와 펼침 메뉴예요. */
    .menu-bar {
        position: absolute;
        inset: 0 0 auto;
        height: 38px;
        display: flex;
        align-items: center;
        gap: 2px;
        padding: 0 12px;
        z-index: 20000;
        background: #ffffff70;
        backdrop-filter: blur(25px);
        border-bottom: 1px solid #ffffff55;
        font-size: 12px;
    }

    .menu-group { position: relative; }

    .menu-trigger {
        height: 30px;
        padding: 0 10px;
        border: 0;
        border-radius: 6px;
        color: #302b40;
        background: transparent;
        cursor: pointer;
    }

    .menu-trigger:hover,
    .menu-trigger[aria-expanded="true"] {
        background: #ffffff66;
    }

    .finder { font-weight: 750; }

    .dropdown {
        position: absolute;
        top: 35px;
        left: 0;
        width: 220px;
        padding: 6px;
        border: 1px solid #ffffffaa;
        border-radius: 11px;
        background: #f9f7f5f5;
        backdrop-filter: blur(25px);
        box-shadow: 0 15px 35px #28203c33;
    }

    .dropdown button {
        display: block;
        width: 100%;
        padding: 9px 11px;
        border: 0;
        border-radius: 6px;
        text-align: left;
        color: #34313c;
        background: transparent;
        cursor: pointer;
        font-size: 12px;
    }

    .dropdown button:hover,
    .dropdown button:focus-visible {
        background: #367be8;
        color: white;
    }

    .dropdown hr {
        border: 0;
        border-top: 1px solid #00000012;
        margin: 5px;
    }

    .clock {
        margin-left: auto;
        padding-left: 6px;
        white-space: nowrap;
        font-size: 11px;
    }

    .app-icon {
        display: grid;
        place-items: center;
        width: 56px;
        height: 56px;
        border: 1px solid #ffffff99;
        border-radius: 16px;
        box-shadow: 0 6px 14px #30204826;
    }

    .app-icon svg {
        width: 30px;
        height: 30px;
        fill: none;
        stroke: currentColor;
        stroke-width: 1.8;
        stroke-linecap: round;
        stroke-linejoin: round;
    }

    .pink-icon {
        color: #bc456e;
        background: linear-gradient(145deg, #fff8fb, #ffd0df);
    }

    .blue-icon {
        color: #3f69b5;
        background: linear-gradient(145deg, #f5fbff, #c9ddff);
    }

    .shortcuts {
        position: absolute;
        top: 57px;
        right: 17px;
        display: flex;
        flex-direction: column;
        gap: 12px;
    }

    .shortcut {
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 8px;
        width: 107px;
        padding: 10px 3px;
        border: 1px solid transparent;
        border-radius: 14px;
        color: white;
        background: transparent;
        cursor: pointer;
    }

    .shortcut:hover {
        border-color: #ffffff55;
        background: #ffffff22;
    }

    .shortcut-label {
        font-size: 12px;
        font-weight: 600;
        text-shadow: 0 1px 5px #00000066;
    }

    /* 위치와 크기는 자바스크립트에서 설정해요. */
    .app-window {
        position: absolute;
        display: flex;
        flex-direction: column;
        overflow: hidden;
        border: 1px solid #ffffffcc;
        border-radius: 20px;
        background: #faf9f9f2;
        backdrop-filter: blur(26px);
        box-shadow: 0 25px 70px #23184447;
        opacity: 0;
        transform: translateY(25px) scale(.95);
        transition:
            opacity 240ms ease,
            transform 320ms cubic-bezier(.2, .8, .2, 1);
    }

    .app-window.visible {
        opacity: 1;
        transform: translateY(0) scale(1);
    }

    /* 드래그 중에는 선택과 불필요한 애니메이션을 막아요. */
    .desktop.dragging,
    .desktop.dragging * {
        user-select: none !important;
        cursor: grabbing !important;
    }

    .app-window.dragging { will-change: left, top; }

    .toolbar {
        display: flex;
        align-items: center;
        gap: 8px;
        min-height: 47px;
        flex-shrink: 0;
        padding: 0 17px;
        background: #ffffff99;
        border-bottom: 1px solid #0000000d;
    }

    .drag-handle {
        cursor: grab;
        touch-action: none;
        user-select: none;
    }

    .dot {
        width: 12px;
        height: 12px;
        flex-shrink: 0;
        border-radius: 50%;
    }

    .yellow { background: #ffbd2e; }
    .green { background: #28c840; }

    .close-dot {
        display: grid;
        place-items: center;
        width: 16px;
        height: 16px;
        padding: 0;
        border: 0;
        border-radius: 50%;
        color: #7b170f;
        background: #ff6058;
        cursor: pointer;
        font-size: 12px;
        line-height: 1;
    }

    .toolbar-title {
        margin-left: 8px;
        color: #74717f;
        font-size: 12px;
    }

    .window-content {
        flex: 1;
        min-height: 0;
        overflow-y: auto;
        padding: 25px;
        scrollbar-width: thin;
    }

    .eyebrow {
        margin: 0 0 8px;
        color: #d6557e;
        font-size: 11px;
        font-weight: 750;
        letter-spacing: 2px;
    }

    h1 {
        margin: 0;
        font-size: clamp(23px, 4vw, 32px);
        letter-spacing: -1px;
    }

    .subtitle {
        margin: 12px 0 7px;
        font-size: 14px;
        font-weight: 650;
    }

    .hint, .footer {
        color: var(--muted);
        font-size: 12px;
        line-height: 1.8;
    }

    .hint { margin: 0 0 21px; }
    .footer { margin: 18px 0 0; font-size: 11px; }

    .menu-list {
        display: flex;
        flex-direction: column;
        gap: 10px;
    }

    .menu-card {
        display: flex;
        align-items: center;
        gap: 9px;
        padding: 10px 12px;
        border: 1px solid white;
        border-radius: 16px;
        background: #ffffffd9;
        box-shadow: 0 3px 12px #1e1e3c09;
    }

    .food-button {
        display: flex;
        flex: 1;
        min-width: 0;
        align-items: center;
        gap: 12px;
        padding: 0;
        border: none;
        text-align: left;
        color: inherit;
        background: transparent;
        cursor: pointer;
    }

    .food-image {
        width: 57px;
        height: 57px;
        flex-shrink: 0;
        object-fit: cover;
        border-radius: 12px;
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
        min-width: 60px;
        flex-shrink: 0;
        padding: 10px;
        border: 1px solid #ffe1e9;
        border-radius: 12px;
        color: #c73560;
        background: #fff1f5;
        cursor: pointer;
        transition: transform 160ms ease;
    }

    .heart-button:active { transform: scale(.9); }

    /* 급식판은 반찬 네 칸과 밥·국 두 칸으로 구성해요. */
    .tray {
        display: grid;
        grid-template-columns: repeat(4, minmax(0, 1fr));
        gap: 10px;
        padding: 14px;
        border: 1px solid #b8c0cb;
        border-radius: 27px;
        background: linear-gradient(145deg, #e4e9ef, #bcc6d1);
        box-shadow: inset 0 2px 3px #ffffffcc;
    }

    .tray-cell {
        display: flex;
        min-width: 0;
        min-height: 137px;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        gap: 9px;
        padding: 10px 5px;
        border: 1px solid #b0bac7;
        border-radius: 18px;
        background: linear-gradient(145deg, #cdd6e0, #edf1f6);
        box-shadow: inset 2px 3px 7px #6e7d922b;
        color: #424c5e;
        cursor: pointer;
    }

    .tray-cell img {
        width: 64px;
        height: 64px;
        max-width: 100%;
        object-fit: cover;
        border-radius: 50%;
    }

    .tray-cell span {
        font-size: 11px;
        font-weight: 650;
        word-break: keep-all;
        line-height: 1.5;
    }

    .tray-cell.large {
        grid-column: span 2;
        min-height: 187px;
    }

    .tray-cell.large img { width: 105px; height: 105px; }

    .dessert {
        display: flex;
        align-items: center;
        gap: 15px;
        margin-top: 18px;
        padding: 14px;
        border: 1px solid #e7e7ed;
        border-radius: 17px;
        background: white;
    }

    .dessert-label {
        color: #888592;
        font-size: 12px;
        white-space: nowrap;
    }

    .dock-position {
        position: absolute;
        bottom: 18px;
        left: 0;
        right: 0;
        display: flex;
        justify-content: center;
        pointer-events: none;
        z-index: 19000;
    }

    .dock {
        display: flex;
        gap: 12px;
        padding: 10px 18px 7px;
        border: 1px solid #ffffff88;
        border-radius: 24px;
        background: #ffffff52;
        backdrop-filter: blur(28px);
        box-shadow: 0 12px 35px #1e1d4633;
        pointer-events: auto;
    }

    .dock-button {
        position: relative;
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 6px;
        padding: 0;
        border: 0;
        background: transparent;
        cursor: pointer;
    }

    .dock-button .app-icon {
        width: 53px;
        height: 53px;
        transition: transform 220ms ease;
    }

    .dock-button:hover .app-icon {
        transform: translateY(-8px) scale(1.08);
    }

    .dock-tooltip {
        position: absolute;
        bottom: calc(100% + 16px);
        padding: 7px 10px;
        border-radius: 9px;
        background: #fffffff2;
        color: #35313f;
        font-size: 12px;
        white-space: nowrap;
        opacity: 0;
        pointer-events: none;
    }

    .dock-button:hover .dock-tooltip,
    .dock-button:focus-visible .dock-tooltip { opacity: 1; }

    .running-dot {
        width: 5px;
        height: 5px;
        border-radius: 50%;
        background: #363247;
        opacity: 0;
    }

    .running-dot.active { opacity: 1; }

    /* 음식 상세 창과 도움말에 사용하는 모달 창이에요. */
    dialog {
        width: min(430px, calc(100% - 30px));
        max-height: calc(100dvh - 40px);
        overflow-y: auto;
        padding: 0;
        border: 1px solid #fffffff2;
        border-radius: 21px;
        color: var(--text);
        background: #fcfcfe;
        box-shadow: 0 30px 90px #14142d4d;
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
        background: #1e193000;
        backdrop-filter: blur(0);
        transition: background 240ms ease, backdrop-filter 240ms ease;
    }

    dialog.visible::backdrop {
        background: #1e193045;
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

    h2 { margin: 12px 0; font-size: 25px; }

    .description {
        margin: 0;
        color: #5f5f69;
        font-size: 14px;
        line-height: 1.85;
        word-break: keep-all;
        white-space: pre-line;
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
        .menu-bar { padding: 0 5px; gap: 0; }
        .menu-trigger { padding: 0 6px; font-size: 11px; }
        .clock { font-size: 10px; }
        .dropdown { width: 185px; }
        .shortcuts {
            top: 49px;
            right: 12px;
            flex-direction: row;
            gap: 2px;
        }
        .shortcut { width: 88px; }
        .shortcut .app-icon { width: 43px; height: 43px; }
        .shortcut-label { font-size: 10px; }
        .window-content { padding: 20px 12px; }
        .food-button { gap: 9px; }
        .food-image { width: 45px; height: 45px; }
        .food-name { font-size: 12px; }
        .food-category { font-size: 10px; }
        .heart-button { min-width: 51px; padding: 9px 6px; }
        .tray { padding: 8px; gap: 6px; border-radius: 19px; }
        .tray-cell { min-height: 119px; border-radius: 13px; }
        .tray-cell img { width: 46px; height: 46px; }
        .tray-cell span { font-size: 10px; }
        .tray-cell.large { min-height: 155px; }
        .tray-cell.large img { width: 80px; height: 80px; }
    }

    @media (prefers-reduced-motion: reduce) {
        *, *::backdrop { transition: none !important; }
    }
</style>
</head>

<body>
<div id="desktop" class="desktop">
    <div class="wallpaper" aria-hidden="true">
        <div class="wave one"></div>
        <div class="wave two"></div>
        <div class="wave three"></div>
    </div>

    <!-- 실제 운영체제가 아닌 웹 앱 안의 Finder 스타일 메뉴바예요. -->
    <nav id="menu-bar" class="menu-bar" aria-label="바탕화면 메뉴">
        <div class="menu-group">
            <button class="menu-trigger finder"
                    aria-expanded="false" aria-controls="menu-finder">
                Finder
            </button>
            <div id="menu-finder" class="dropdown" hidden>
                <button data-action="about">두근두근 급식실 정보</button>
                <hr>
                <button data-action="desktop">바탕화면 보기</button>
            </div>
        </div>

        <div class="menu-group">
            <button class="menu-trigger"
                    aria-expanded="false" aria-controls="menu-app">
                앱
            </button>
            <div id="menu-app" class="dropdown" hidden>
                <button data-action="meal">오늘의 급식 열기</button>
                <button data-action="tray">오늘의 급식판 열기</button>
            </div>
        </div>

        <div class="menu-group">
            <button class="menu-trigger"
                    aria-expanded="false" aria-controls="menu-go">
                이동
            </button>
            <div id="menu-go" class="dropdown" hidden>
                <button data-action="meal">오늘의 급식으로 이동</button>
                <button data-action="tray">오늘의 급식판으로 이동</button>
                <hr>
                <button data-action="desktop">바탕화면 보기</button>
            </div>
        </div>

        <div class="menu-group">
            <button class="menu-trigger"
                    aria-expanded="false" aria-controls="menu-window">
                윈도우
            </button>
            <div id="menu-window" class="dropdown" hidden>
                <button data-action="arrange">창 위치 정리</button>
                <button data-action="close-active">현재 창 닫기</button>
                <button data-action="desktop">모든 창 닫기</button>
            </div>
        </div>

        <div class="menu-group">
            <button class="menu-trigger"
                    aria-expanded="false" aria-controls="menu-help">
                도움말
            </button>
            <div id="menu-help" class="dropdown" hidden>
                <button data-action="help">사용 방법</button>
            </div>
        </div>

        <time id="clock" class="clock"></time>
    </nav>

    <div id="shortcuts" class="shortcuts"></div>

    <section id="meal-window" class="app-window"
             aria-labelledby="meal-title" hidden>
        <header class="toolbar drag-handle" title="잡아서 창 이동">
            <button class="close-dot" aria-label="오늘의 급식 창 닫기">×</button>
            <span class="dot yellow" aria-hidden="true"></span>
            <span class="dot green" aria-hidden="true"></span>
            <span class="toolbar-title">오늘의 급식</span>
        </header>
        <main class="window-content">
            <p class="eyebrow">TODAY’S LUNCH</p>
            <h1 id="meal-title">두근두근 급식실</h1>
            <p class="subtitle">12월 3일(목) · 점심</p>
            <p class="hint">
                사진이나 이름을 누르면 음식 정보가 열려요.<br>
                창 위쪽 바를 잡으면 위치를 옮길 수 있어요.
            </p>
            <div id="menu-list" class="menu-list"></div>
            <p class="footer">
                하트는 현재 브라우저 탭에 저장되며
                다른 사용자와 공유되지 않아요.
            </p>
        </main>
    </section>

    <section id="tray-window" class="app-window"
             aria-labelledby="tray-title" hidden>
        <header class="toolbar drag-handle" title="잡아서 창 이동">
            <button class="close-dot" aria-label="오늘의 급식판 창 닫기">×</button>
            <span class="dot yellow" aria-hidden="true"></span>
            <span class="dot green" aria-hidden="true"></span>
            <span class="toolbar-title">오늘의 급식판</span>
        </header>
        <main class="window-content">
            <p class="eyebrow">TODAY’S TRAY</p>
            <h1 id="tray-title">오늘의 급식판</h1>
            <p class="subtitle">12월 3일(목) · 점심</p>
            <p class="hint">
                오늘의 메뉴를 급식판에 담아 봤어요.<br>
                음식을 누르면 자세한 정보를 볼 수 있어요.
            </p>
            <div id="tray" class="tray" aria-label="급식판 미리보기"></div>
            <div class="dessert">
                <span class="dessert-label">곁들임</span>
                <div id="dessert-food" style="flex:1;min-width:0;"></div>
            </div>
            <p class="footer">
                메뉴 구성을 이해하기 위한 예시 배치입니다.<br>
                실제 배식 위치와 양, 급식판 모양은 다를 수 있어요.
            </p>
        </main>
    </section>

    <div class="dock-position">
        <nav id="dock" class="dock" aria-label="앱 Dock"></nav>
    </div>

    <dialog id="info-dialog" aria-labelledby="detail-name"
            aria-describedby="detail-description">
        <div class="toolbar">
            <button id="close-detail" class="close-dot"
                    aria-label="정보 창 닫기">×</button>
            <span class="dot yellow" aria-hidden="true"></span>
            <span class="dot green" aria-hidden="true"></span>
            <span class="toolbar-title">정보</span>
        </div>
        <div class="detail-content">
            <img id="detail-image" class="detail-image" alt="">
            <span id="detail-category" class="badge"></span>
            <h2 id="detail-name"></h2>
            <p id="detail-description" class="description"></p>
            <div id="detail-notice" class="notice">
                일반적인 음식 소개입니다. 실제 재료·영양·알레르기 정보는
                학교의 공식 급식 안내를 확인해 주세요.
            </div>
        </div>
    </dialog>
</div>

<script>
    const menus = __MENU_DATA__;
    const desktop = document.getElementById("desktop");
    const reduceMotion = matchMedia("(prefers-reduced-motion: reduce)");
    const storageKey = "dugeun-lunch-hearts-v1";

    const mealIcon = `
        <svg viewBox="0 0 32 32" aria-hidden="true">
            <rect x="6" y="4" width="20" height="24" rx="4"/>
            <path d="M11 11h10M11 16h10M11 21h6"/>
        </svg>
    `;
    const trayIcon = `
        <svg viewBox="0 0 32 32" aria-hidden="true">
            <rect x="3" y="6" width="26" height="20" rx="5"/>
            <path d="M3 15h26M12 6v9M21 6v9M16 15v11"/>
        </svg>
    `;

    const apps = {
        meal: {title: "오늘의 급식", icon: mealIcon, color: "pink-icon"},
        tray: {title: "오늘의 급식판", icon: trayIcon, color: "blue-icon"}
    };

    let topLayer = 10;
    let activeId = null;

    const clamp = (value, min, max) =>
        Math.max(min, Math.min(value, Math.max(min, max)));

    // 화면 크기에 맞는 창의 기본 위치와 크기를 계산해요.
    function initialGeometry(id) {
        const mobile = desktop.clientWidth <= 640;
        const width = mobile
            ? desktop.clientWidth - 20
            : Math.min(680, desktop.clientWidth - 170);

        return {
            x: mobile ? 10 : (id === "meal" ? 25 : 60),
            y: mobile ? (id === "meal" ? 157 : 180)
                      : (id === "meal" ? 73 : 108),
            width: width,
            height: mobile ? 665 : 755
        };
    }

    // 창이 메뉴바나 Dock 밖으로 벗어나지 않도록 제한해요.
    function applyGeometry(app) {
        const g = app.geometry;
        g.width = Math.min(g.width, desktop.clientWidth - 20);
        g.height = Math.min(g.height, desktop.clientHeight - 160);
        g.x = clamp(g.x, 0, desktop.clientWidth - g.width);
        g.y = clamp(g.y, 42, desktop.clientHeight - 110 - g.height);

        Object.assign(app.window.style, {
            left: g.x + "px",
            top: g.y + "px",
            width: g.width + "px",
            height: g.height + "px"
        });
    }

    function bringToFront(id) {
        activeId = id;

        // 메뉴바와 Dock보다 아래에서 창 순서를 바꿔요.
        if (topLayer > 18000) {
            Object.values(apps).forEach((app, index) => {
                app.window.style.zIndex = 10 + index;
            });
            topLayer = 20;
        }
        apps[id].window.style.zIndex = ++topLayer;
    }

    function setRunning(id, running) {
        const app = apps[id];
        app.running = running;
        app.shortcut.setAttribute("aria-expanded", String(running));
        app.dockButton.setAttribute("aria-expanded", String(running));
        app.dockButton.querySelector(".running-dot").classList.toggle(
            "active", running
        );
    }

    function openApp(id, trigger, moveFocus = true) {
        const app = apps[id];
        closeMenus();

        if (trigger) app.opener = trigger;
        if (app.timer !== null) {
            clearTimeout(app.timer);
            app.timer = null;
        }

        app.window.hidden = false;
        app.window.inert = false;
        applyGeometry(app);

        void app.window.offsetWidth;
        app.window.classList.add("visible");
        setRunning(id, true);
        bringToFront(id);

        if (moveFocus) {
            app.window.querySelector(".close-dot").focus({
                preventScroll: true
            });
        }
    }

    function closeApp(id) {
        const app = apps[id];
        if (!app.running || app.timer !== null) return;

        app.opener.focus({preventScroll: true});
        app.window.inert = true;
        app.window.classList.remove("visible");
        setRunning(id, false);

        const remaining = Object.keys(apps).filter(key => apps[key].running);
        activeId = remaining.length ? remaining[remaining.length - 1] : null;
        if (activeId) bringToFront(activeId);

        app.timer = setTimeout(() => {
            app.window.hidden = true;
            app.timer = null;
        }, reduceMotion.matches ? 0 : 340);
    }

    // マウス 대신 포인터 이벤트를 사용해 터치로도 이동할 수 있어요.
    function enableDragging(id) {
        const app = apps[id];
        const handle = app.window.querySelector(".drag-handle");
        let drag = null;
        let frame = null;

        function paint() {
            frame = null;
            applyGeometry(app);
        }

        handle.addEventListener("pointerdown", event => {
            if (event.button !== 0 || event.target.closest("button")) return;
            if (!app.running) return;

            event.preventDefault();
            closeMenus();
            bringToFront(id);

            drag = {
                pointerId: event.pointerId,
                startX: event.clientX,
                startY: event.clientY,
                windowX: app.geometry.x,
                windowY: app.geometry.y
            };

            handle.setPointerCapture(event.pointerId);
            desktop.classList.add("dragging");
            app.window.classList.add("dragging");
        });

        handle.addEventListener("pointermove", event => {
            if (!drag || event.pointerId !== drag.pointerId) return;

            app.geometry.x = clamp(
                drag.windowX + event.clientX - drag.startX,
                0,
                desktop.clientWidth - app.geometry.width
            );
            app.geometry.y = clamp(
                drag.windowY + event.clientY - drag.startY,
                42,
                desktop.clientHeight - 110 - app.geometry.height
            );

            // 화면 갱신 주기에 맞춰 위치를 반영해 움직임을 부드럽게 해요.
            if (frame === null) frame = requestAnimationFrame(paint);
        });

        function stopDrag(event) {
            if (!drag || event.pointerId !== drag.pointerId) return;

            const pointerId = drag.pointerId;
            drag = null;

            if (frame !== null) {
                cancelAnimationFrame(frame);
                frame = null;
            }
            applyGeometry(app);

            desktop.classList.remove("dragging");
            app.window.classList.remove("dragging");

            if (handle.hasPointerCapture(pointerId)) {
                handle.releasePointerCapture(pointerId);
            }
        }

        handle.addEventListener("pointerup", stopDrag);
        handle.addEventListener("pointercancel", stopDrag);
        handle.addEventListener("lostpointercapture", stopDrag);
    }

    // 바탕화면과 Dock에 앱 바로가기를 만들어요.
    Object.entries(apps).forEach(([id, app]) => {
        app.window = document.getElementById(id + "-window");
        app.geometry = initialGeometry(id);
        app.timer = null;
        app.running = false;

        const shortcut = document.createElement("button");
        shortcut.className = "shortcut";
        shortcut.innerHTML = `
            <span class="app-icon ${app.color}">${app.icon}</span>
            <span class="shortcut-label">${app.title}</span>
        `;

        const dockButton = document.createElement("button");
        dockButton.className = "dock-button";
        dockButton.innerHTML = `
            <span class="dock-tooltip">${app.title}</span>
            <span class="app-icon ${app.color}">${app.icon}</span>
            <span class="running-dot" aria-hidden="true"></span>
        `;

        [shortcut, dockButton].forEach(button => {
            button.setAttribute("aria-label", app.title + " 열기");
            button.setAttribute("aria-controls", id + "-window");
            button.setAttribute("aria-expanded", "false");
            button.addEventListener("click", () => openApp(id, button));
        });

        app.shortcut = shortcut;
        app.dockButton = dockButton;
        app.opener = shortcut;

        document.getElementById("shortcuts").append(shortcut);
        document.getElementById("dock").append(dockButton);

        app.window.addEventListener("pointerdown", () => bringToFront(id));
        app.window.addEventListener("focusin", () => bringToFront(id));
        app.window.querySelector(".close-dot").addEventListener(
            "click", () => closeApp(id)
        );

        applyGeometry(app);
        enableDragging(id);
    });

    // 브라우저 너비가 바뀌면 창이 화면 밖에 남지 않게 조정해요.
    let previousWidth = desktop.clientWidth;
    new ResizeObserver(() => {
        if (desktop.clientWidth === previousWidth) return;
        previousWidth = desktop.clientWidth;

        Object.entries(apps).forEach(([id, app]) => {
            app.geometry.width = initialGeometry(id).width;
            applyGeometry(app);
        });
    }).observe(desktop);

    function updateClock() {
        document.getElementById("clock").textContent =
            new Date().toLocaleTimeString("ko-KR", {
                hour: "2-digit", minute: "2-digit"
            });
    }
    updateClock();
    setInterval(updateClock, 1000);

    // 메뉴바의 펼침 메뉴를 열고 닫아요.
    const menuTriggers = [...document.querySelectorAll(".menu-trigger")];

    function closeMenus() {
        menuTriggers.forEach(button => {
            button.setAttribute("aria-expanded", "false");
            document.getElementById(
                button.getAttribute("aria-controls")
            ).hidden = true;
        });
    }

    menuTriggers.forEach(button => {
        button.addEventListener("click", () => {
            const wasOpen = button.getAttribute("aria-expanded") === "true";
            closeMenus();

            if (!wasOpen) {
                button.setAttribute("aria-expanded", "true");
                document.getElementById(
                    button.getAttribute("aria-controls")
                ).hidden = false;
            }
        });

        // 키보드 아래 화살표로 첫 메뉴 항목에 접근할 수 있어요.
        button.addEventListener("keydown", event => {
            if (event.key !== "ArrowDown") return;
            event.preventDefault();
            closeMenus();
            button.setAttribute("aria-expanded", "true");
            const panel = document.getElementById(
                button.getAttribute("aria-controls")
            );
            panel.hidden = false;
            panel.querySelector("button").focus();
        });
    });

    document.addEventListener("pointerdown", event => {
        if (!event.target.closest("#menu-bar")) closeMenus();
    });

    document.addEventListener("keydown", event => {
        if (event.key === "Escape" && !dialog.open) {
            const openTrigger = menuTriggers.find(
                button => button.getAttribute("aria-expanded") === "true"
            );
            closeMenus();
            if (openTrigger) openTrigger.focus();
        }
    });

    // 하트 수를 저장하고 불러와요.
    let counts = {};
    try {
        const saved = JSON.parse(sessionStorage.getItem(storageKey) || "{}");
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
            // 저장이 차단되어도 현재 화면에서는 하트를 사용할 수 있어요.
        }
    }

    const dialog = document.getElementById("info-dialog");
    let detailClosing = false;
    let detailTrigger = null;

    // 음식 정보와 도움말은 같은 모달 창을 활용해요.
    function showInfo(title, description, trigger, menu = null) {
        if (dialog.open || detailClosing) return;
        detailTrigger = trigger;

        document.getElementById("detail-name").textContent = title;
        document.getElementById("detail-description").textContent =
            description;

        const image = document.getElementById("detail-image");
        const badge = document.getElementById("detail-category");
        const notice = document.getElementById("detail-notice");

        image.hidden = !menu;
        badge.hidden = !menu;
        notice.hidden = !menu;

        if (menu) {
            image.src = menu.image;
            image.alt = menu.name;
            badge.textContent = menu.category;
        }

        dialog.showModal();
        void dialog.offsetWidth;
        dialog.classList.add("visible");
    }

    function closeInfo() {
        if (!dialog.open || detailClosing) return;
        detailClosing = true;
        dialog.classList.remove("visible");

        setTimeout(() => {
            dialog.close();
            detailClosing = false;
            if (detailTrigger) {
                detailTrigger.focus({preventScroll: true});
            }
        }, reduceMotion.matches ? 0 : 340);
    }

    document.getElementById("close-detail").addEventListener(
        "click", closeInfo
    );

    dialog.addEventListener("cancel", event => {
        event.preventDefault();
        closeInfo();
    });

    dialog.addEventListener("click", event => {
        if (event.target !== dialog) return;
        const rect = dialog.getBoundingClientRect();

        if (
            event.clientX < rect.left || event.clientX > rect.right ||
            event.clientY < rect.top || event.clientY > rect.bottom
        ) {
            closeInfo();
        }
    });

    // 메뉴바의 각 항목이 실제 기능을 실행하도록 연결해요.
    document.querySelectorAll("[data-action]").forEach(button => {
        button.addEventListener("click", () => {
            const action = button.dataset.action;
            const groupTrigger = button.closest(".menu-group")
                .querySelector(".menu-trigger");

            closeMenus();
            groupTrigger.focus();

            if (action === "meal" || action === "tray") {
                openApp(action, apps[action].shortcut);
            } else if (action === "desktop") {
                Object.keys(apps).forEach(closeApp);
            } else if (action === "close-active") {
                if (activeId) closeApp(activeId);
            } else if (action === "arrange") {
                Object.entries(apps).forEach(([id, app]) => {
                    app.geometry = initialGeometry(id);
                    applyGeometry(app);
                });
            } else if (action === "help") {
                showInfo(
                    "사용 방법",
                    "• 바탕화면이나 Dock에서 앱을 열어요.\\n" +
                    "• 창 위쪽 바를 잡아 드래그하면 이동해요.\\n" +
                    "• 빨간 버튼으로 해당 창을 닫아요.\\n" +
                    "• 겹친 창은 클릭하면 앞으로 나와요.\\n" +
                    "• 윈도우 → 창 위치 정리로 원래 위치에 놓아요.\\n" +
                    "• 음식 상세 창은 빨간 버튼, 바깥 클릭, Esc로 닫아요.",
                    groupTrigger
                );
            } else if (action === "about") {
                showInfo(
                    "두근두근 급식실",
                    "오늘의 급식과 급식판 구성을 살펴보는 학습용 웹 앱입니다.\\n\\n" +
                    "Finder 스타일 메뉴바와 바탕화면은 웹 화면 안에서 동작하며, " +
                    "실제 macOS나 컴퓨터 파일에 접근하지 않습니다.",
                    groupTrigger
                );
            }
        });
    });

    function openFood(menu, trigger) {
        showInfo(menu.name, menu.description, trigger, menu);
    }

    function makeFoodButton(menu) {
        const button = document.createElement("button");
        button.className = "food-button";
        button.setAttribute("aria-label", menu.name + " 정보 보기");
        button.setAttribute("aria-haspopup", "dialog");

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
        button.append(image, text);
        button.addEventListener("click", () => openFood(menu, button));
        return button;
    }

    // 오늘의 급식 목록을 만들어요.
    menus.forEach(menu => {
        if (
            !Number.isSafeInteger(counts[menu.name]) ||
            counts[menu.name] < 0
        ) {
            counts[menu.name] = 0;
        }

        const card = document.createElement("div");
        card.className = "menu-card";

        const heart = document.createElement("button");
        heart.className = "heart-button";

        function updateHeart() {
            heart.textContent = "❤️ " + counts[menu.name];
            heart.setAttribute(
                "aria-label",
                menu.name + " 하트 추가, 현재 " + counts[menu.name] + "개"
            );
        }

        updateHeart();
        heart.addEventListener("click", () => {
            counts[menu.name] += 1;
            updateHeart();
            saveCounts();
        });

        card.append(makeFoodButton(menu), heart);
        document.getElementById("menu-list").append(card);
    });

    // 반찬 네 가지를 위쪽, 밥과 국을 아래쪽에 배치해요.
    const trayOrder = [3, 4, 5, 6, 0, 2];

    trayOrder.forEach((menuIndex, position) => {
        const menu = menus[menuIndex];
        const cell = document.createElement("button");
        cell.className = "tray-cell" + (position >= 4 ? " large" : "");
        cell.setAttribute("aria-label", menu.name + " 정보 보기");
        cell.setAttribute("aria-haspopup", "dialog");

        const image = document.createElement("img");
        image.src = menu.image;
        image.alt = "";
        image.loading = "lazy";

        const name = document.createElement("span");
        name.textContent = menu.name;

        cell.append(image, name);
        cell.addEventListener("click", () => openFood(menu, cell));
        document.getElementById("tray").append(cell);
    });

    document.getElementById("dessert-food").append(
        makeFoodButton(menus[1])
    );

    // 처음 접속하면 오늘의 급식 창만 열어 둬요.
    openApp("meal", apps.meal.shortcut, false);
</script>
</body>
</html>
"""

# 음식 데이터를 화면 코드에 넣어요.
html = html.replace("__MENU_DATA__", menu_json)

# 바탕화면과 앱을 스트림릿 안에 표시해요.
components.html(
    html,
    height=980,
    scrolling=False,
)
