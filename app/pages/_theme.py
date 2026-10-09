import base64
import html

import streamlit as st

TOTAL_STEPS = 6

_THEME_CSS = r"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;700&family=JetBrains+Mono:wght@400;700&display=swap');

:root {
    --ink: #000000;
    --paper: #F4F1EA;
    --surface: #FFFFFF;
    --accent: #FFE600;
    --danger: #FF3B30;
    --muted: #555555;
    --border: 3px solid var(--ink);
    --border-thin: 2px solid var(--ink);
    --shadow: 4px 4px 0 var(--ink);
    --font-sans: 'Space Grotesk', 'Helvetica Neue', Arial, sans-serif;
    --font-mono: 'JetBrains Mono', 'Consolas', monospace;
}

/* ---------- Base ---------- */
html, body, [class*="css"], .stApp, .stMarkdown, button, input, textarea, select {
    font-family: var(--font-sans) !important;
}

/* Brutalism = no rounded corners anywhere */
.stApp *, .stApp *::before, .stApp *::after {
    border-radius: 0 !important;
}

[data-testid="stAppViewContainer"] {
    background: var(--paper);
}

[data-testid="stHeader"] {
    background: var(--paper);
    border-bottom: var(--border);
}

h1, h2, h3, h4, h5, h6 {
    font-family: var(--font-sans) !important;
    font-weight: 700 !important;
    text-transform: uppercase;
    letter-spacing: -0.02em;
    color: var(--ink) !important;
}

code {
    font-family: var(--font-mono) !important;
    background: var(--accent) !important;
    color: var(--ink) !important;
    padding: 0 0.3em;
}

/* ---------- Sidebar ---------- */
[data-testid="stSidebar"] {
    background: var(--surface);
    border-right: var(--border);
}

[data-testid="stSidebarHeader"] {
    padding: 0.75rem 1rem 0;
    height: auto;
}

[data-testid="stSidebarCollapseButton"] button {
    border: var(--border-thin) !important;
    background: var(--surface) !important;
    color: var(--ink) !important;
}

[data-testid="stSidebarCollapseButton"] button:hover {
    background: var(--accent) !important;
}

[data-testid="stSidebarUserContent"] {
    padding-top: 0.25rem;
}

/* Brand block */
.tkm-brand {
    background: var(--ink);
    padding: 0.9rem 1rem;
}

.tkm-brand-name {
    font-family: var(--font-mono);
    font-weight: 700;
    font-size: 1rem;
    letter-spacing: 0.04em;
    color: var(--accent);
}

.tkm-brand-sub {
    font-family: var(--font-mono);
    font-size: 0.72rem;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #BBBBBB;
    margin-top: 0.2rem;
}

/* Progress */
.tkm-progress {
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-family: var(--font-mono);
    font-weight: 700;
    font-size: 0.75rem;
    letter-spacing: 0.1em;
    border-bottom: var(--border);
    padding: 0.9rem 0 0.6rem;
}

.tkm-progress-bar {
    font-size: 1rem;
    letter-spacing: 0.15em;
}

/* Step list: every nav row is a keyed container whose whole area is clickable */
[class*="st-key-nav-"] {
    position: relative;
    gap: 0 !important;
}

[class*="st-key-nav-"] [data-testid="stElementContainer"],
[class*="st-key-nav-"] [data-testid="stMarkdown"],
[class*="st-key-nav-"] [data-testid="stMarkdownContainer"],
[class*="st-key-nav-"] [data-testid="stPageLink"],
[class*="st-key-nav-"] [data-testid="stPageLink-NavLink"] {
    position: static !important;
}

[class*="st-key-nav-"] [data-testid="stPageLink"] a {
    border: none !important;
    box-shadow: none !important;
    background: transparent !important;
    padding: 0 !important;
    margin: 0 !important;
    transform: none !important;
}

[class*="st-key-nav-"] [data-testid="stPageLink"] a::after {
    content: "";
    position: absolute;
    inset: 0;
}

[class*="st-key-nav-"] [data-testid="stPageLink"] a p,
[class*="st-key-nav-"] [data-testid="stPageLink"] a span {
    font-family: var(--font-sans) !important;
    font-size: 0.95rem !important;
    font-weight: 700 !important;
    text-transform: uppercase;
    letter-spacing: 0.01em;
    line-height: 1.2;
    white-space: normal !important;
    overflow: visible !important;
}

.st-key-nav-home-done, .st-key-nav-home-current,
.st-key-nav-guide-done, .st-key-nav-guide-current {
    border: var(--border-thin);
    background: var(--surface);
    padding: 0.55rem 0.8rem;
}

.st-key-nav-home-current, .st-key-nav-guide-current { background: var(--accent); }
.st-key-nav-home-done:hover, .st-key-nav-guide-done:hover { background: var(--accent); }

.st-key-nav-steps {
    border: var(--border);
    box-shadow: var(--shadow);
    background: var(--surface);
    gap: 0 !important;
}

[class*="st-key-nav-step-"] {
    min-height: 3.4rem;
    padding: 0.7rem 2rem 0.7rem 3.4rem;
    border-left: 8px solid transparent;
    background: var(--surface);
    transition: background 0.08s ease;
}

.st-key-nav-steps > [data-testid="stLayoutWrapper"] + [data-testid="stLayoutWrapper"] > [class*="st-key-nav-step-"] {
    border-top: var(--border-thin);
}

/* The number badge is absolutely positioned, so its markdown line takes no space */
[class*="st-key-nav-step-"] > [data-testid="stElementContainer"]:first-child p {
    line-height: 0;
    margin: 0;
}

[data-testid="stSidebar"][aria-expanded="true"] {
    min-width: 330px !important;
    max-width: 330px !important;
}

/* Undo Streamlit's negative element margins so rows size to their content */
[class*="st-key-nav-"] [data-testid="stElementContainer"],
[class*="st-key-nav-"] [data-testid="stMarkdownContainer"] {
    margin: 0 !important;
}

[class*="st-key-nav-step-"]:hover {
    background: var(--paper);
    border-left-color: var(--ink);
}

.tkm-nav-num {
    position: absolute;
    left: 0.6rem;
    top: 0.65rem;
    width: 2.1rem;
    text-align: center;
    font-family: var(--font-mono);
    font-weight: 700;
    font-size: 1.05rem;
    border: var(--border-thin);
    background: var(--surface);
    padding: 0.1rem 0;
    line-height: 1.5;
}

.tkm-nav-hint {
    font-size: 0.78rem;
    color: var(--muted);
    margin-top: 0.15rem;
    line-height: 1.3;
}

[class*="st-key-nav-step-todo"] [data-testid="stPageLink"] a p,
[class*="st-key-nav-step-todo"] [data-testid="stPageLink"] a span,
[class*="st-key-nav-step-todo"] .tkm-nav-num {
    color: #8A8A8A !important;
    border-color: #8A8A8A;
}

[class*="st-key-nav-step-current"] {
    background: var(--accent) !important;
    border-left-color: var(--ink);
}

[class*="st-key-nav-step-current"] .tkm-nav-num {
    background: var(--ink);
    color: var(--accent);
}

[class*="st-key-nav-step-current"] .tkm-nav-hint { color: var(--ink); }

[class*="st-key-nav-step-current"]::after {
    content: "\2192";
    position: absolute;
    right: 0.8rem;
    top: 0.7rem;
    font-weight: 700;
    font-size: 1.1rem;
}

.tkm-here {
    display: inline-block;
    line-height: 1.5;
    font-family: var(--font-mono);
    font-size: 0.62rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    background: var(--ink);
    color: var(--surface);
    padding: 0.1rem 0.4rem;
    margin-bottom: 0.3rem;
}

/* ---------- Mobile step bar (hidden on desktop) ---------- */
.st-key-stepbar { display: none !important; }

@media (max-width: 640px) {
    /* The sidebar overlays the page on phones; the step bar replaces it */
    [data-testid="stSidebar"],
    [data-testid="stExpandSidebarButton"],
    [data-testid="stSidebarCollapsedControl"] {
        display: none !important;
    }

    .st-key-stepbar {
        display: flex !important;
        flex-direction: row !important;
        gap: 0 !important;
        border: var(--border);
        box-shadow: var(--shadow);
        background: var(--surface);
        margin-bottom: 0.5rem;
    }

    .st-key-stepbar > [data-testid="stLayoutWrapper"] {
        flex: 1 1 0;
        min-width: 0;
    }

    .st-key-stepbar > [data-testid="stLayoutWrapper"] + [data-testid="stLayoutWrapper"] {
        border-left: var(--border-thin);
    }

    [class*="st-key-stepbar-"] { gap: 0 !important; }

    [class*="st-key-stepbar-"] [data-testid="stElementContainer"] { margin: 0 !important; }

    [class*="st-key-stepbar-"] [data-testid="stElementContainer"],
    [class*="st-key-stepbar-"] [data-testid="stPageLink"],
    [class*="st-key-stepbar-"] [data-testid="stPageLink"] > div {
        width: 100% !important;
    }

    [class*="st-key-stepbar-"] [data-testid="stPageLink"] a {
        width: 100% !important;
        display: flex !important;
        justify-content: center;
        align-items: center;
        min-height: 48px;
        margin: 0 !important;
        padding: 0 !important;
        border: none !important;
        box-shadow: none !important;
        transform: none !important;
        background: var(--surface) !important;
    }

    [class*="st-key-stepbar-"] [data-testid="stPageLink"] a p,
    [class*="st-key-stepbar-"] [data-testid="stPageLink"] a span {
        font-family: var(--font-mono) !important;
        font-size: 1rem !important;
    }

    [class*="st-key-stepbar-current"] [data-testid="stPageLink"] a {
        background: var(--accent) !important;
        box-shadow: inset 0 -5px 0 var(--ink) !important;
    }

    /* Tighter page chrome */
    :root { --shadow: 3px 3px 0 var(--ink); }

    [data-testid="stMainBlockContainer"], .block-container {
        padding-top: 3.5rem !important;
        padding-left: 1rem !important;
        padding-right: 1rem !important;
    }

    .tkm-hero { margin-bottom: 1.25rem; }

    /* 44px+ touch targets */
    [data-testid="stCheckbox"] label,
    [data-testid="stRadio"] label {
        min-height: 44px;
        align-items: center;
    }

    [data-testid="stNumberInput"] button { min-width: 44px; }

    div[data-testid="stButton"] button,
    div[data-testid="stFormSubmitButton"] button,
    div[data-testid="stDownloadButton"] button {
        min-height: 48px;
        width: 100%;
    }
}

/* Next-step footer */
.tkm-next-rule {
    border-top: var(--border);
    margin-top: 2.5rem;
}

.st-key-next-step [data-testid="stPageLink"] a {
    background: var(--accent) !important;
    padding: 0.8rem 1.2rem !important;
}

.st-key-next-step [data-testid="stPageLink"] a:hover {
    background: var(--ink) !important;
}

.st-key-next-step [data-testid="stPageLink"] a:hover p,
.st-key-next-step [data-testid="stPageLink"] a:hover span {
    color: var(--accent) !important;
}

/* ---------- Cards: st.container(border=True) ---------- */
div[data-testid="stVerticalBlockBorderWrapper"],
div[data-testid="stLayoutWrapper"] > div[data-testid="stVerticalBlock"]:not([class*="st-key-"]) {
    background: var(--surface);
    border: var(--border) !important;
    box-shadow: var(--shadow);
    padding: 0.5rem;
}

/* ---------- Buttons (square, hard shadow, press-in) ---------- */
div[data-testid="stButton"] button,
div[data-testid="stFormSubmitButton"] button,
div[data-testid="stDownloadButton"] button,
[data-testid="stPageLink"] a,
[data-testid="stFileUploaderDropzone"] button,
.tkm-btn {
    background: var(--surface) !important;
    color: var(--ink) !important;
    border: var(--border) !important;
    box-shadow: var(--shadow);
    font-weight: 700 !important;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    transition: transform 0.08s ease, box-shadow 0.08s ease;
}

div[data-testid="stButton"] button p,
div[data-testid="stFormSubmitButton"] button p,
div[data-testid="stDownloadButton"] button p,
[data-testid="stPageLink"] a p,
[data-testid="stPageLink"] a span {
    color: var(--ink) !important;
    font-weight: 700 !important;
}

div[data-testid="stButton"] button:hover,
div[data-testid="stFormSubmitButton"] button:hover,
div[data-testid="stDownloadButton"] button:hover,
[data-testid="stPageLink"] a:hover,
.tkm-btn:hover {
    background: var(--accent) !important;
    border-color: var(--ink) !important;
    color: var(--ink) !important;
}

div[data-testid="stButton"] button:active,
div[data-testid="stFormSubmitButton"] button:active,
div[data-testid="stDownloadButton"] button:active,
[data-testid="stPageLink"] a:active,
.tkm-btn:active {
    transform: translate(4px, 4px);
    box-shadow: none;
}

div[data-testid="stButton"] button:focus-visible,
div[data-testid="stFormSubmitButton"] button:focus-visible,
div[data-testid="stDownloadButton"] button:focus-visible,
.tkm-btn:focus-visible {
    outline: 3px solid var(--ink) !important;
    outline-offset: 3px;
}

button[kind="primary"],
button[kind="primaryFormSubmit"],
div[data-testid="stButton"] button[kind="primary"] {
    background: var(--accent) !important;
}

button[kind="primary"]:hover,
button[kind="primaryFormSubmit"]:hover,
div[data-testid="stButton"] button[kind="primary"]:hover {
    background: var(--ink) !important;
}

button[kind="primary"]:hover p,
button[kind="primaryFormSubmit"]:hover p {
    color: var(--accent) !important;
}

.tkm-btn {
    display: inline-block;
    padding: 0.8rem 1.4rem;
    margin-bottom: 1.25rem;
    font-size: 1rem;
    text-decoration: none !important;
}

/* ---------- Inputs ---------- */
[data-testid="stTextInput"] input,
[data-testid="stNumberInput"] input,
[data-testid="stTextArea"] textarea {
    background: var(--surface) !important;
    color: var(--ink) !important;
    font-family: var(--font-mono) !important;
}

[data-testid="stTextInput"] [data-baseweb="input"],
[data-testid="stNumberInput"] [data-baseweb="input"],
[data-testid="stTextArea"] [data-baseweb="textarea"],
[data-baseweb="select"] > div {
    border: var(--border-thin) !important;
    background: var(--surface) !important;
}

[data-testid="stTextInput"] [data-baseweb="input"]:focus-within,
[data-testid="stNumberInput"] [data-baseweb="input"]:focus-within,
[data-testid="stTextArea"] [data-baseweb="textarea"]:focus-within {
    border: var(--border) !important;
    box-shadow: var(--shadow) !important;
}

[data-testid="stNumberInput"] button {
    border-left: var(--border-thin) !important;
    background: var(--surface) !important;
    color: var(--ink) !important;
}

[data-testid="stNumberInput"] button:hover {
    background: var(--accent) !important;
}

[data-testid="stCheckbox"] [data-baseweb="checkbox"] > span:first-child {
    border: var(--border-thin) !important;
}

/* ---------- Tabs: square blocks ---------- */
[data-testid="stTabs"] [data-baseweb="tab-list"] {
    border: var(--border-thin);
    background: var(--surface);
    gap: 0;
    display: flex;
    align-items: stretch;
}

[data-testid="stTabs"] [data-baseweb="tab-border"],
[data-testid="stTabs"] [data-baseweb="tab-highlight"] {
    display: none;
}

[data-testid="stTabs"] button[data-baseweb="tab"] {
    flex: 1;
    display: flex;
    align-items: center;
    justify-content: center;
    height: auto;
    margin: 0;
    padding: 0.5rem 0.8rem;
    background: transparent;
}

[data-testid="stTabs"] button[data-baseweb="tab"] + button[data-baseweb="tab"] {
    border-left: var(--border-thin);
}

[data-testid="stTabs"] button[aria-selected="true"] {
    background: var(--ink);
}

[data-testid="stTabs"] button[data-baseweb="tab"] p {
    font-weight: 700;
    text-transform: uppercase;
    font-size: 0.8rem;
}

[data-testid="stTabs"] button[aria-selected="true"] p {
    color: var(--surface) !important;
}

/* ---------- Forms, alerts, uploader ---------- */
[data-testid="stForm"] {
    border: var(--border-thin);
    background: var(--paper);
}

[data-testid="stAlertContainer"], [data-testid="stAlert"] > div {
    background: var(--surface) !important;
    border: var(--border-thin) !important;
    border-left-width: 10px !important;
    color: var(--ink) !important;
}

[data-testid="stAlertContentError"] { color: var(--ink) !important; }

[data-testid="stAlertContainer"] p { color: var(--ink) !important; }

[data-testid="stFileUploaderDropzone"] {
    background: var(--paper);
    border: 3px dashed var(--ink);
}

[data-testid="stFileUploaderDropzone"]:hover {
    background: var(--accent);
}

/* ---------- Tables, metrics, embeds ---------- */
[data-testid="stDataFrame"], [data-testid="stTable"] {
    border: var(--border-thin);
    background: var(--surface);
}

[data-testid="stMetric"] {
    background: var(--surface);
    border: var(--border-thin);
    padding: 1rem 1.25rem;
}

[data-testid="stMetricLabel"] p {
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    font-size: 0.8rem;
}

[data-testid="stMetricValue"] {
    font-family: var(--font-mono) !important;
    font-weight: 700;
    color: var(--ink);
}

iframe {
    border: var(--border-thin);
    background: var(--surface);
}

hr { border-top: var(--border) !important; }

::-webkit-scrollbar { width: 12px; height: 12px; }
::-webkit-scrollbar-track { background: var(--paper); }
::-webkit-scrollbar-thumb { background: var(--ink); }

/* ---------- Custom blocks ---------- */
.tkm-hero {
    border-bottom: 6px solid var(--ink);
    padding: 0.5rem 0 1rem;
    margin-bottom: 1.75rem;
}

.tkm-hero-kicker {
    display: inline-block;
    font-family: var(--font-mono);
    font-weight: 700;
    font-size: 0.8rem;
    letter-spacing: 0.1em;
    background: var(--ink);
    color: var(--accent);
    padding: 0.2rem 0.6rem;
    margin-bottom: 0.6rem;
}

.tkm-hero-title {
    display: block;
    font-size: clamp(2rem, 5vw, 3.4rem);
    font-weight: 700;
    line-height: 1;
    text-transform: uppercase;
    letter-spacing: -0.03em;
    color: var(--ink);
}

.tkm-hero-subtitle {
    color: var(--muted);
    margin-top: 0.6rem;
    font-size: 1rem;
    max-width: 60ch;
}

/* Number boxes (stats_row) */
.tkm-stats { display: grid; grid-template-columns: repeat(4, 1fr); gap: 1rem; }
.tkm-stat { background: var(--surface); border: var(--border); box-shadow: var(--shadow); padding: .8rem 1rem; }
.tkm-stat span { display: block; font-family: var(--font-mono); font-size: .72rem; font-weight: 700;
    letter-spacing: .08em; text-transform: uppercase; color: var(--muted); }
.tkm-stat b { display: block; font-family: var(--font-mono); font-size: 1.7rem; line-height: 1.2; margin-top: .2rem; }
@media (max-width: 640px) { .tkm-stats { grid-template-columns: 1fr 1fr; gap: .6rem; } .tkm-stat b { font-size: 1.35rem; } }

/* Home: the example-school link is a quiet text link under the two big buttons */
.stApp .st-key-home-example [data-testid="stButton"] button {
    border: none !important; box-shadow: none !important; background: transparent !important;
    padding: .2rem 0 !important; min-height: 0; text-transform: none; transform: none !important;
}
.stApp .st-key-home-example [data-testid="stButton"] button p {
    font-weight: 500 !important; text-decoration: underline; text-underline-offset: 3px; font-size: .98rem;
}
.stApp .st-key-home-example [data-testid="stButton"] button:hover p { background: var(--accent); }
.st-key-home-example { margin-top: .4rem; }

/* "How does this step work?" link in every step hero: opens the guide in a new tab */
.tkm-help {
    display: inline-block;
    margin: 0 0 0.6rem 0.5rem;
    padding: 0.15rem 0.6rem;
    border: var(--border-thin);
    background: var(--surface);
    font-family: var(--font-mono);
    font-weight: 700;
    font-size: 0.8rem;
    letter-spacing: 0.04em;
    color: var(--ink) !important;
    text-decoration: none !important;
}

.tkm-help:hover { background: var(--accent); }

/* ---------- Home ---------- */
.tkm-home-kicker {
    display: inline-block;
    font-family: var(--font-mono);
    font-weight: 700;
    font-size: 0.8rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    background: var(--ink);
    color: var(--accent);
    padding: 0.25rem 0.7rem;
    margin: 2.5rem 0 1.2rem;
}

.tkm-home-title {
    font-size: clamp(2.6rem, 5.6vw, 4.7rem) !important;
    line-height: 0.95 !important;
    letter-spacing: -0.045em !important;
    margin: 0 0 1.2rem !important;
    padding: 0 !important;
    max-width: 13ch;
}

.tkm-home-title mark {
    background: var(--accent);
    color: var(--ink);
    padding: 0 0.12em;
    box-decoration-break: clone;
    -webkit-box-decoration-break: clone;
}

.tkm-home-sub {
    font-size: 1.15rem;
    line-height: 1.45;
    max-width: 34ch;
    color: #222;
    margin: 0 0 2rem;
}

.st-key-home-cta { column-gap: 1.2rem !important; row-gap: 1.6rem !important; flex-wrap: wrap; }

/* The two big buttons (Home + end of the guide) */
[class*="st-key-cta-"] [data-testid="stPageLink"] a {
    padding: 1rem 1.4rem !important;
    border: var(--border) !important;
    transition: transform 0.1s ease, box-shadow 0.1s ease, background 0.1s ease;
}

[class*="st-key-cta-"] [data-testid="stPageLink"] a p,
[class*="st-key-cta-"] [data-testid="stPageLink"] a span {
    font-size: 1.05rem !important;
    letter-spacing: 0.05em;
}

[class*="st-key-cta-start"] [data-testid="stPageLink"] a {
    background: var(--ink) !important;
    box-shadow: 6px 6px 0 var(--accent), 6px 6px 0 3px var(--ink) !important;
}

[class*="st-key-cta-start"] [data-testid="stPageLink"] a p,
[class*="st-key-cta-start"] [data-testid="stPageLink"] a span {
    color: var(--accent) !important;
}

[class*="st-key-cta-guide"] [data-testid="stPageLink"] a {
    background: var(--surface) !important;
    box-shadow: 6px 6px 0 var(--ink) !important;
}

[class*="st-key-cta-"] [data-testid="stPageLink"] a:hover {
    transform: translate(-2px, -2px);
}

[class*="st-key-cta-start"] [data-testid="stPageLink"] a:hover {
    background: var(--accent) !important;
    box-shadow: 8px 8px 0 var(--ink) !important;
}

[class*="st-key-cta-start"] [data-testid="stPageLink"] a:hover p,
[class*="st-key-cta-start"] [data-testid="stPageLink"] a:hover span {
    color: var(--ink) !important;
}

[class*="st-key-cta-guide"] [data-testid="stPageLink"] a:hover {
    background: var(--accent) !important;
    box-shadow: 8px 8px 0 var(--ink) !important;
}

[class*="st-key-cta-"] [data-testid="stPageLink"] a:active {
    transform: translate(4px, 4px);
    box-shadow: none !important;
}

@media (max-width: 640px) {
    .tkm-home-kicker { margin-top: 0.5rem; }
    .st-key-home-cta, .st-key-home-cta > [data-testid="stLayoutWrapper"],
    [class*="st-key-cta-"], [class*="st-key-cta-"] [data-testid="stPageLink"],
    [class*="st-key-cta-"] [data-testid="stPageLink"] a { width: 100% !important; }
    .st-key-home-cta > [data-testid="stLayoutWrapper"] { flex: 1 1 100% !important; }
    [class*="st-key-cta-"] [data-testid="stElementContainer"],
    [class*="st-key-cta-"] [data-testid="stPageLink"] > div { width: 100% !important; }
    [class*="st-key-cta-"] [data-testid="stPageLink"] a { justify-content: center; }
}
</style>
"""


def svg_img(svg: str, alt: str = "", cls: str = "") -> str:
    """An <img> holding the SVG as a data: URI. st.html sanitizes away inline <svg>
    elements but keeps images; CSS animations inside the SVG still play."""
    data = base64.b64encode(svg.encode("utf-8")).decode("ascii")
    alt_attr = f'alt="{html.escape(alt, quote=True)}"' if alt else 'alt="" aria-hidden="true"'
    return f'<img class="{cls}" {alt_attr} src="data:image/svg+xml;base64,{data}">'


def inject_theme():
    """Inject the shared brutalist CSS. Call once near the top of every page."""
    st.markdown(_THEME_CSS, unsafe_allow_html=True)


def stats_row(items: list[tuple[str, str]]) -> None:
    """A row of number boxes (label, value) - st.metric cuts long values like "350 / 350" short."""
    boxes = "".join(f'<div class="tkm-stat"><span>{html.escape(label)}</span><b>{html.escape(value)}</b></div>'
                    for label, value in items)
    st.html(f'<div class="tkm-stats">{boxes}</div>')


def hero_header(title: str, subtitle: str = "", step: int | None = None):
    """The hero banner at the top of every page. With a step number it shows a
    "STEP 0N OF 06" kicker and a link to that step's slide in the guide (a new
    tab, so the work on this page is never interrupted)."""
    kicker_html = help_link = ""
    if step is not None:
        kicker_html = f'<span class="tkm-hero-kicker">STEP {step:02} OF {TOTAL_STEPS:02}</span>'
        help_link = (f'<a class="tkm-help" href="Guide?step={step}" target="_blank" rel="noopener">'
                     f'? How does this step work ↗</a>')
    st.markdown(
        f'<div class="tkm-hero">{kicker_html}{help_link}'
        f'<span class="tkm-hero-title">{html.escape(title)}</span>'
        f'<div class="tkm-hero-subtitle">{html.escape(subtitle)}</div></div>',
        unsafe_allow_html=True,
    )
