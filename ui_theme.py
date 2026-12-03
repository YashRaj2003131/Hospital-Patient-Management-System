
"""Visual layer for the Hospital Patient Management app."""

import html
from datetime import date

import streamlit as st


CSS = """<style>

@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;700;800&family=IBM+Plex+Sans:wght@400;500;600&display=swap');

:root {
    --ink: #0b3b2e;
    --g: #16845b;
    --g2: #0f6b49;
    --mint: #e8f5ef;
    --bg: #f3f7f5;
    --line: #dbe8e1;
    --tx: #1b2f27;
    --mu: #5f766b;
    --crit: #d6403f;
    --critbg: #fff3f3;
}

/* =========================================
   GENERAL APPLICATION
========================================= */

html, body, .stApp,
[data-testid="stAppViewContainer"] {
    font-family: 'IBM Plex Sans', sans-serif;
}

.stApp {
    background: var(--bg);
    color: var(--tx);
}

h1, h2, h3, h4 {
    font-family: 'Bricolage Grotesque', sans-serif !important;
    color: var(--ink) !important;
    letter-spacing: -.01em;
}

[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu, footer {
    visibility: hidden;
}

.block-container {
    padding-top: 2rem;
    max-width: 1180px;
}

hr {
    border-color: var(--line) !important;
}

/* =========================================
   SIDEBAR
========================================= */

[data-testid="stSidebar"] {
    background: var(--ink);
}

[data-testid="stSidebar"] hr {
    border-color: #ffffff22 !important;
}

[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p,
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #8fb9a8 !important;
}

[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 4px;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    width: 100%;
    padding: 10px 12px;
    border-radius: 9px;
    cursor: pointer;
}

[data-testid="stSidebar"] [role="radiogroup"] label>div:first-child {
    display: none;
}

[data-testid="stSidebar"] [role="radiogroup"] label p {
    color: #d5e8df;
    font-size: 15px;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: #ffffff14;
}

[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background: var(--mint);
}

[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) p {
    color: var(--ink);
    font-weight: 600;
}

.brand {
    display: flex;
    gap: 12px;
    align-items: center;
    margin: 4px 0 22px;
}

.brand svg {
    width: 42px;
    height: 42px;
    flex: none;
}

.brand b {
    display: block;
    color: #fff;
    font: 800 21px/1.1 'Bricolage Grotesque', sans-serif;
}

.brand span {
    color: #8fb9a8;
    font-size: 13px;
}

/* =========================================
   PAGE HEADERS
========================================= */

.pt {
    font: 800 34px/1.15 'Bricolage Grotesque', sans-serif;
    color: var(--ink);
}

.ps {
    color: var(--mu);
    font-size: 16px;
    margin: 2px 0 10px;
}

/* =========================================
   DASHBOARD HERO
========================================= */

.hero {
    background: var(--ink);
    color: #fff;
    border-radius: 18px;
    padding: 28px 32px 78px;
    position: relative;
    overflow: hidden;
    margin-bottom: 18px;
}

.hero .k {
    color: #8fd4b6;
    font-size: 14px;
}

.hero .t {
    font: 800 40px/1.1 'Bricolage Grotesque', sans-serif;
    margin: 6px 0;
}

.hero .l {
    color: #c3dccf;
    font-size: 17px;
}

.ecg {
    position: absolute;
    left: 0;
    right: 0;
    bottom: 0;
    width: 100%;
    height: 64px;
}

.ecg path {
    fill: none;
    stroke: #2dd4a7;
    stroke-width: 2.5;
    stroke-linejoin: round;
    stroke-dasharray: 1200;
    animation: beat 4.5s linear infinite;
}

.ecg.crit path {
    stroke: #ff6b6b;
}

@keyframes beat {
    from { stroke-dashoffset: 1200; }
    to { stroke-dashoffset: -1200; }
}

@media(prefers-reduced-motion:reduce) {
    .ecg path {
        animation: none;
        stroke-dasharray: none;
    }
}

/* =========================================
   DASHBOARD METRICS
========================================= */

[data-testid="stMetric"] {
    background: #fff;
    border: 1px solid var(--line);
    border-left: 5px solid var(--g);
    border-radius: 12px;
    padding: 14px 18px;
}

[data-testid="stMetricLabel"] p {
    color: var(--mu) !important;
}

[data-testid="stMetricValue"] {
    color: var(--ink) !important;
    font-family: 'Bricolage Grotesque', sans-serif;
    font-weight: 800;
}

/* =========================================
   MODULE CARDS
========================================= */

.mc {
    background: #fff;
    border: 1px solid var(--line);
    border-radius: 14px;
    padding: 18px;
    min-height: 128px;
    margin-bottom: 8px;
}

.mc i {
    font-style: normal;
    font-size: 26px;
}

.mc b {
    display: block;
    font: 700 18px 'Bricolage Grotesque', sans-serif;
    color: var(--ink);
    margin-top: 4px;
}

.mc span {
    color: var(--mu);
    font-size: 14px;
}

/* =========================================
   PATIENT CARDS
========================================= */

.pc {
    display: flex;
    gap: 14px;
    align-items: flex-start;
    background: #fff;
    border: 1px solid var(--line);
    border-left: 5px solid var(--g);
    border-radius: 12px;
    padding: 14px 16px;
    margin: 0 0 10px;
}

.pc.crit {
    border-left-color: var(--crit);
    background: var(--critbg);
}

.pos {
    flex: none;
    width: 34px;
    height: 34px;
    border-radius: 50%;
    background: var(--mint);
    color: var(--g2);
    font: 700 15px 'Bricolage Grotesque', sans-serif;
    display: grid;
    place-items: center;
}

.pn {
    font: 700 18px 'Bricolage Grotesque', sans-serif;
    color: var(--ink);
    display: flex;
    gap: 10px;
    align-items: center;
    flex-wrap: wrap;
}

.chip {
    font: 500 12px 'IBM Plex Sans', sans-serif;
    padding: 2px 10px;
    border-radius: 99px;
}

.chip.n {
    background: var(--mint);
    color: var(--g2);
}

.chip.c {
    background: var(--crit);
    color: #fff;
}

.pm {
    display: flex;
    gap: 18px;
    flex-wrap: wrap;
    color: var(--mu);
    font-size: 14px;
    margin-top: 2px;
}

.pd {
    margin-top: 6px;
}

/* =========================================
   GENERAL BUTTONS AND INPUTS
========================================= */

.stButton>button {
    border-radius: 10px;
    min-height: 44px;
    font-weight: 600;
    background: #fff;
    color: var(--ink);
    border: 1px solid var(--line);
    transition: .15s;
}

.stButton>button:hover {
    border-color: var(--g);
    color: var(--g2);
    background: var(--mint);
}

.stButton>button[kind="primary"],
[data-testid="stBaseButton-primary"] {
    background: var(--g) !important;
    color: #fff !important;
    border-color: var(--g) !important;
}

.stButton>button[kind="primary"]:hover,
[data-testid="stBaseButton-primary"]:hover {
    background: var(--g2) !important;
    border-color: var(--g2) !important;
}

.stButton>button:focus-visible {
    outline: 3px solid #2dd4a7;
    outline-offset: 2px;
}

div[data-baseweb="input"],
div[data-baseweb="textarea"],
div[data-baseweb="select"]>div {
    background: #fff !important;
    border-radius: 9px !important;
}

[data-testid="stWidgetLabel"] p {
    font-weight: 500;
}

[data-testid="stAlert"] {
    border-radius: 10px;
}

[data-testid="stDataFrame"],
[data-testid="stTable"] {
    background: #fff;
    border: 1px solid var(--line);
    border-radius: 12px;
    overflow: hidden;
}

/* =========================================
   PATIENT REGISTRATION PAGE
========================================= */

.st-key-registration-page {
    max-width: 100%;
}

/* Registration heading */

.registration-heading {
    display: flex;
    align-items: center;
    gap: 16px;
    margin: 8px 0 20px;
}

.registration-icon {
    width: 58px;
    height: 58px;
    min-width: 58px;
    display: grid;
    place-items: center;
    border-radius: 16px;
    background: #e3f4eb;
    color: #0f8056;
    font-size: 30px;
    font-weight: 700;
}

.registration-heading h1 {
    margin: 0;
    font-family: 'Bricolage Grotesque', sans-serif;
    font-size: 32px;
    font-weight: 800;
    color: #0b3b2e;
}

.registration-heading p {
    margin: 4px 0 0;
    color: #65796f;
    font-size: 15px;
}

/* Registration form card */

.st-key-registration-form-card {
    background: #ffffff;
    border: 1px solid #dceae2;
    border-radius: 18px;
    padding: 24px 26px;
    box-shadow: 0 5px 20px rgba(17, 70, 48, 0.05);
    margin-top: 12px;
}

/* Form section heading */

.registration-section-title {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 20px;
}

.registration-section-title > span {
    width: 38px;
    height: 38px;
    display: grid;
    place-items: center;
    border-radius: 11px;
    background: #e8f5ef;
    color: #16845b;
    font-size: 24px;
    font-weight: 600;
}

.registration-section-title h3 {
    margin: 0;
    font-size: 21px;
    color: #0b3b2e;
}

.registration-section-title p {
    margin: 3px 0 0;
    color: #718278;
    font-size: 13px;
}

/* Input labels */

.st-key-registration-page [data-testid="stWidgetLabel"] p {
    color: #254638;
    font-size: 14px;
    font-weight: 600;
}

/* Input fields */

.st-key-registration-page div[data-baseweb="input"],
.st-key-registration-page div[data-baseweb="textarea"],
.st-key-registration-page div[data-baseweb="select"] > div {
    border: 1px solid #d8e6de;
    border-radius: 10px !important;
    background: #fbfdfc !important;
    min-height: 44px;
    transition: border-color .2s, box-shadow .2s;
}

.st-key-registration-page div[data-baseweb="input"]:focus-within,
.st-key-registration-page div[data-baseweb="textarea"]:focus-within,
.st-key-registration-page div[data-baseweb="select"] > div:focus-within {
    border-color: #16845b !important;
    box-shadow: 0 0 0 3px rgba(22, 132, 91, .10);
}

.st-key-registration-page textarea {
    background: #fbfdfc !important;
    line-height: 1.5;
}

/* Priority selection */

.priority-heading {
    color: #254638;
    font-size: 14px;
    font-weight: 600;
    margin: 10px 0 8px;
}

.st-key-registration-page [data-testid="stRadio"] [role="radiogroup"] {
    display: flex;
    gap: 12px;
    flex-wrap: wrap;
}

.st-key-registration-page [data-testid="stRadio"] [role="radiogroup"] > label {
    flex: 1;
    min-width: 110px;
    padding: 12px 15px;
    border: 1px solid #dce8e0;
    border-radius: 11px;
    background: #f8fbf9;
    transition: .2s ease;
}

.st-key-registration-page [data-testid="stRadio"] [role="radiogroup"] > label:nth-child(1) {
    border-color: #b9e5cc;
    background: #effaf3;
}

.st-key-registration-page [data-testid="stRadio"] [role="radiogroup"] > label:nth-child(2) {
    border-color: #f5d39a;
    background: #fff8eb;
}

.st-key-registration-page [data-testid="stRadio"] [role="radiogroup"] > label:nth-child(3) {
    border-color: #f0b8b8;
    background: #fff2f2;
}

.st-key-registration-page [data-testid="stRadio"] [role="radiogroup"] > label:nth-child(1):has(input:checked) {
    border: 2px solid #16845b;
    background: #e0f5e9;
}

.st-key-registration-page [data-testid="stRadio"] [role="radiogroup"] > label:nth-child(2):has(input:checked) {
    border: 2px solid #e99a27;
    background: #fff0d6;
}

.st-key-registration-page [data-testid="stRadio"] [role="radiogroup"] > label:nth-child(3):has(input:checked) {
    border: 2px solid #d6403f;
    background: #ffe5e5;
}

/* Register button */

.st-key-registration-page [data-testid="stFormSubmitButton"] button {
    min-height: 50px;
    margin-top: 12px;
    border-radius: 11px;
    background: #16845b !important;
    border: 1px solid #16845b !important;
    color: #ffffff !important;
    font-size: 16px;
    font-weight: 700;
    box-shadow: 0 4px 10px rgba(22, 132, 91, .15);
    transition: .2s ease;
}

.st-key-registration-page [data-testid="stFormSubmitButton"] button:hover {
    background: #0f6b49 !important;
    border-color: #0f6b49 !important;
    transform: translateY(-1px);
    box-shadow: 0 6px 14px rgba(22, 132, 91, .2);
}

/* Back button */

.st-key-registration_back button {
    min-height: 40px;
    border-radius: 9px;
    background: #ffffff;
    border: 1px solid #d8e6de;
    color: #245640;
    font-weight: 600;
}

/* Undo registration card */

.st-key-undo-registration-card {
    background: #ffffff;
    border: 1px solid #eadfda;
    border-radius: 16px;
    padding: 20px 24px;
    box-shadow: 0 4px 16px rgba(70, 40, 30, .04);
    margin-top: 18px;
}

.undo-heading {
    display: flex;
    align-items: center;
    gap: 13px;
    margin-bottom: 14px;
}

.undo-icon {
    width: 42px;
    height: 42px;
    min-width: 42px;
    display: grid;
    place-items: center;
    border-radius: 12px;
    background: #fff2e9;
    color: #b75b2c;
    font-size: 26px;
    font-weight: 700;
}

.undo-heading h3 {
    margin: 0;
    font-size: 19px;
    color: #49352d;
}

.undo-heading p {
    margin: 4px 0 0;
    color: #81736c;
    font-size: 13px;
}

.st-key-undo-registration-card button {
    border-radius: 10px;
    min-height: 43px;
}

/* Confirmation dialog */

[data-testid="stDialog"] {
    border-radius: 16px;
}

[data-testid="stDialog"] button {
    border-radius: 9px;
}


/* =========================================
   SEARCH PATIENT PAGE
========================================= */

.search-page-heading {
    display: flex;
    align-items: center;
    gap: 16px;
    margin: 8px 0 20px;
}

.search-page-icon {
    width: 58px;
    height: 58px;
    min-width: 58px;
    display: grid;
    place-items: center;
    border-radius: 16px;
    background: #e3f4eb;
    color: #0f8056;
    font-size: 38px;
    font-weight: 600;
}

.search-page-heading h1 {
    margin: 0;
    font: 800 32px/1.15 'Bricolage Grotesque', sans-serif;
    color: #0b3b2e;
}

.search-page-heading p {
    margin: 5px 0 0;
    color: #65796f;
    font-size: 15px;
}

/* Search card */

.st-key-search-card {
    background: #ffffff;
    border: 1px solid #dceae2;
    border-radius: 18px;
    padding: 26px;
    box-shadow: 0 6px 22px rgba(17, 70, 48, 0.06);
    margin-top: 8px;
}

/* Card heading */

.search-card-heading {
    display: flex;
    align-items: center;
    gap: 13px;
    margin-bottom: 22px;
}

.search-card-icon {
    width: 44px;
    height: 44px;
    display: grid;
    place-items: center;
    border-radius: 12px;
    background: #e8f5ef;
    color: #16845b;
    font-size: 30px;
}

.search-card-heading h3 {
    margin: 0;
    font-size: 22px;
    color: #0b3b2e;
}

.search-card-heading p {
    margin: 4px 0 0;
    color: #718278;
    font-size: 13px;
}

/* Search input */

.st-key-search-card [data-testid="stWidgetLabel"] p {
    color: #254638;
    font-size: 14px;
    font-weight: 600;
}

.st-key-search-card div[data-baseweb="input"] {
    min-height: 52px;
    border: 1px solid #d8e6de;
    border-radius: 12px !important;
    background: #fbfdfc !important;
    transition: border-color .2s, box-shadow .2s;
}

.st-key-search-card div[data-baseweb="input"]:focus-within {
    border-color: #16845b !important;
    box-shadow: 0 0 0 3px rgba(22, 132, 91, .10);
}

.st-key-search-card input {
    font-size: 15px;
}

/* Search information */

.search-info {
    display: flex;
    gap: 11px;
    align-items: flex-start;
    padding: 13px 15px;
    margin: 14px 0 18px;
    background: #f0f8f3;
    border: 1px solid #d9ecdf;
    border-radius: 11px;
}

.search-info > span {
    color: #16845b;
    font-size: 20px;
    font-weight: 700;
}

.search-info b {
    display: block;
    color: #155b40;
    font-size: 13px;
}

.search-info p {
    margin: 3px 0 0;
    color: #61776b;
    font-size: 13px;
    line-height: 1.5;
}

/* Search button */

.st-key-search-card [data-testid="stBaseButton-primary"] {
    min-height: 49px;
    border-radius: 11px !important;
    background: #16845b !important;
    border: 1px solid #16845b !important;
    color: #ffffff !important;
    font-size: 15px;
    font-weight: 700;
    box-shadow: 0 4px 10px rgba(22, 132, 91, .15);
    transition: .2s ease;
}

.st-key-search-card [data-testid="stBaseButton-primary"]:hover {
    background: #0f6b49 !important;
    border-color: #0f6b49 !important;
    transform: translateY(-1px);
    box-shadow: 0 6px 14px rgba(22, 132, 91, .2);
}

/* Search result */

.search-result-heading {
    display: flex;
    align-items: center;
    gap: 9px;
    margin: 24px 0 13px;
    color: #0b3b2e;
    font: 700 19px 'Bricolage Grotesque', sans-serif;
}

.search-result-heading span {
    display: grid;
    place-items: center;
    width: 27px;
    height: 27px;
    border-radius: 50%;
    background: #e3f4eb;
    color: #16845b;
    font-size: 15px;
}

/* Empty state */

.search-empty-state {
    text-align: center;
    padding: 28px 18px;
    margin-top: 20px;
    background: #f8fbf9;
    border: 1px dashed #cbded2;
    border-radius: 14px;
}

.search-empty-icon {
    width: 58px;
    height: 58px;
    display: grid;
    place-items: center;
    margin: 0 auto 12px;
    border-radius: 50%;
    background: #e8f5ef;
    color: #16845b;
    font-size: 36px;
}

.search-empty-state h3 {
    margin: 0 0 7px;
    font-size: 20px;
    color: #0b3b2e;
}

.search-empty-state p {
    max-width: 430px;
    margin: 0 auto;
    color: #718278;
    font-size: 14px;
    line-height: 1.6;
}

/* Search page responsive layout */

@media (max-width: 760px) {

    .search-page-heading {
        gap: 11px;
    }

    .search-page-icon {
        width: 48px;
        height: 48px;
        min-width: 48px;
        font-size: 32px;
    }

    .search-page-heading h1 {
        font-size: 26px;
    }

    .search-page-heading p {
        font-size: 13px;
    }

    .st-key-search-card {
        padding: 17px;
    }

    .search-card-heading h3 {
        font-size: 19px;
    }
}

@media (max-width: 480px) {

    .search-page-heading h1 {
        font-size: 23px;
    }

    .search-empty-state {
        padding: 22px 12px;
    }
}


/* =========================================
   RESPONSIVE DESIGN
========================================= */

@media (max-width: 760px) {

    .pt {
        font-size: 27px;
    }

    .hero .t {
        font-size: 30px;
    }

    .hero {
        padding: 22px 20px 74px;
    }

    .registration-heading {
        gap: 11px;
    }

    .registration-icon {
        width: 48px;
        height: 48px;
        min-width: 48px;
        font-size: 25px;
    }

    .registration-heading h1 {
        font-size: 25px;
    }

    .registration-heading p {
        font-size: 13px;
    }

    .st-key-registration-form-card,
    .st-key-undo-registration-card {
        padding: 16px;
    }

    .st-key-registration-page [data-testid="stRadio"] [role="radiogroup"] {
        gap: 7px;
    }

    .st-key-registration-page [data-testid="stRadio"] [role="radiogroup"] > label {
        min-width: 90px;
        padding: 10px 8px;
    }
}

@media (max-width: 480px) {

    .registration-heading h1 {
        font-size: 22px;
    }

    .st-key-registration-page [data-testid="stRadio"] [role="radiogroup"] > label {
        min-width: 100%;
    }
}

/* =========================================
   SORTING ALGORITHMS PAGE
========================================= */

.st-key-sorting-page {
    width: 100%;
}

/* Main heading */

.sorting-heading {
    display: flex;
    align-items: center;
    gap: 16px;
    margin: 8px 0 20px;
}

.sorting-heading-icon {
    width: 58px;
    height: 58px;
    min-width: 58px;
    display: grid;
    place-items: center;
    border-radius: 16px;
    background: #e3f4eb;
    color: #0f8056;
    font-size: 36px;
    font-weight: 700;
}

.sorting-heading h1 {
    margin: 0;
    font: 800 32px/1.15 'Bricolage Grotesque', sans-serif;
    color: #0b3b2e;
}

.sorting-heading p {
    margin: 5px 0 0;
    color: #65796f;
    font-size: 15px;
}

/* Section heading */

.sorting-section-heading {
    margin: 22px 0 16px;
}

.sorting-section-heading h3 {
    margin: 0;
    font-size: 23px;
    color: #0b3b2e;
}

.sorting-section-heading p {
    margin: 4px 0 0;
    color: #718278;
    font-size: 14px;
}

/* Algorithm cards */

.st-key-sort-insertion-card,
.st-key-sort-bubble-card,
.st-key-sort-selection-card,
.st-key-sort-merge-card {
    background: #ffffff;
    border: 1px solid #dceae2;
    border-radius: 16px;
    padding: 21px;
    min-height: 215px;
    box-shadow: 0 5px 18px rgba(17, 70, 48, 0.05);
    transition: transform .2s ease, box-shadow .2s ease;
    margin-bottom: 20px;
}

.st-key-sort-insertion-card:hover,
.st-key-sort-bubble-card:hover,
.st-key-sort-selection-card:hover,
.st-key-sort-merge-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 9px 24px rgba(17, 70, 48, 0.09);
}

/* Card headings */

.sort-card-heading {
    display: flex;
    align-items: center;
    gap: 13px;
    margin-bottom: 14px;
}

.sort-icon {
    width: 46px;
    height: 46px;
    min-width: 46px;
    display: grid;
    place-items: center;
    border-radius: 12px;
    background: #e8f5ef;
    color: #16845b;
    font-size: 23px;
    font-weight: 700;
}

.sort-card-heading h3 {
    margin: 0;
    font-size: 19px;
    color: #0b3b2e;
}

.sort-tag {
    display: inline-block;
    margin-top: 5px;
    padding: 3px 9px;
    border-radius: 20px;
    background: #e8f5ef;
    color: #16845b;
    font-size: 11px;
    font-weight: 600;
}

.sort-description {
    min-height: 44px;
    margin: 0 0 16px;
    color: #65796f;
    font-size: 14px;
    line-height: 1.6;
}

/* Green Run buttons */

.st-key-sort-insertion-card [data-testid="stBaseButton-primary"],
.st-key-sort-bubble-card [data-testid="stBaseButton-primary"],
.st-key-sort-selection-card [data-testid="stBaseButton-primary"],
.st-key-sort-merge-card [data-testid="stBaseButton-primary"] {
    min-height: 45px;
    border-radius: 10px !important;
    background: #16845b !important;
    border: 1px solid #16845b !important;
    color: #ffffff !important;
    font-weight: 700;
    transition: .2s ease;
}

.st-key-sort-insertion-card [data-testid="stBaseButton-primary"]:hover,
.st-key-sort-bubble-card [data-testid="stBaseButton-primary"]:hover,
.st-key-sort-selection-card [data-testid="stBaseButton-primary"]:hover,
.st-key-sort-merge-card [data-testid="stBaseButton-primary"]:hover {
    background: #0f6b49 !important;
    border-color: #0f6b49 !important;
    transform: translateY(-1px);
}

/* Quick Sort emergency card */

.st-key-sort-quick-card {
    background: #ffffff;
    border: 1px solid #f0d4d2;
    border-left: 5px solid #d6403f;
    border-radius: 16px;
    padding: 23px;
    margin: 4px 0 22px;
    box-shadow: 0 5px 18px rgba(120, 35, 35, 0.05);
}

.quick-sort-heading {
    display: flex;
    align-items: center;
    gap: 14px;
    margin-bottom: 14px;
}

.quick-sort-icon {
    width: 49px;
    height: 49px;
    min-width: 49px;
    display: grid;
    place-items: center;
    border-radius: 13px;
    background: #fff0ef;
    font-size: 25px;
}

.quick-sort-heading h3 {
    margin: 0;
    color: #9d2929 !important;
    font-size: 21px;
}

.quick-sort-tag {
    display: inline-block;
    margin-top: 5px;
    padding: 3px 9px;
    border-radius: 20px;
    background: #fff0ef;
    color: #b53636;
    font-size: 11px;
    font-weight: 700;
}

/* Priority labels */

.priority-legend {
    display: flex;
    gap: 20px;
    flex-wrap: wrap;
    margin: 13px 0 18px;
    font-size: 13px;
    font-weight: 600;
}

.emergency-label {
    color: #c63838;
}

.normal-label {
    color: #16845b;
}

/* Quick Sort button */

.st-key-sort-quick-card [data-testid="stBaseButton-primary"] {
    min-height: 47px;
    border-radius: 10px !important;
    background: #c83e3e !important;
    border: 1px solid #c83e3e !important;
    color: #ffffff !important;
    font-weight: 700;
    transition: .2s ease;
}

.st-key-sort-quick-card [data-testid="stBaseButton-primary"]:hover {
    background: #a92e2e !important;
    border-color: #a92e2e !important;
    transform: translateY(-1px);
}

/* Responsive sorting page */

@media (max-width: 760px) {

    .sorting-heading {
        gap: 11px;
    }

    .sorting-heading-icon {
        width: 48px;
        height: 48px;
        min-width: 48px;
        font-size: 30px;
    }

    .sorting-heading h1 {
        font-size: 26px;
    }

    .sorting-heading p {
        font-size: 13px;
    }

    .st-key-sort-insertion-card,
    .st-key-sort-bubble-card,
    .st-key-sort-selection-card,
    .st-key-sort-merge-card,
    .st-key-sort-quick-card {
        padding: 16px;
    }

    .sorting-section-heading h3 {
        font-size: 20px;
    }
}

@media (max-width: 480px) {

    .sorting-heading h1 {
        font-size: 23px;
    }

    .sort-card-heading h3 {
        font-size: 17px;
    }

    .quick-sort-heading h3 {
        font-size: 18px;
    }

    .priority-legend {
        gap: 10px;
    }
}

/* =========================================
   REGISTRATION SUCCESS DISPLAY
========================================= */

.registration-success-banner {
    display: flex;
    align-items: center;
    gap: 15px;
    padding: 17px 20px;
    margin: 22px 0 16px;
    background: #eaf8ef;
    border: 1px solid #c8e9d2;
    border-radius: 14px;
    animation: registrationPop .45s ease-out;
}

.success-check {
    width: 43px;
    height: 43px;
    min-width: 43px;
    display: grid;
    place-items: center;
    border-radius: 50%;
    background: #16845b;
    color: white;
    font-size: 25px;
    font-weight: 800;
    box-shadow: 0 3px 9px rgba(22, 132, 91, .2);
}

.registration-success-banner h3 {
    margin: 0;
    color: #12633f !important;
    font-size: 19px;
    font-weight: 700;
}

.registration-success-banner p {
    margin: 4px 0 0;
    color: #527463;
    font-size: 13px;
}

/* Patient details card */

.registration-patient-card {
    padding: 23px;
    margin-bottom: 18px;
    background: #ffffff;
    border: 1px solid #dceae2;
    border-left: 5px solid #16845b;
    border-radius: 15px;
    box-shadow: 0 5px 20px rgba(17, 70, 48, .06);
    animation: registrationPop .55s ease-out;
}

.registration-patient-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 15px;
    flex-wrap: wrap;
    padding-bottom: 18px;
    border-bottom: 1px solid #e7eee9;
}

.registration-patient-label {
    color: #718278;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1px;
}

.registration-patient-name {
    margin-top: 5px;
    color: #0b3b2e;
    font-family: 'Bricolage Grotesque', sans-serif;
    font-size: 25px;
    font-weight: 800;
    overflow-wrap: anywhere;
}

/* Priority badges */

.registration-priority {
    display: inline-block;
    padding: 7px 14px;
    border-radius: 30px;
    font-size: 12px;
    font-weight: 700;
}

.registration-priority.normal {
    background: #e5f6eb;
    color: #147344;
}

.registration-priority.medium {
    background: #fff1d9;
    color: #a96308;
}

.registration-priority.emergency {
    background: #ffe7e7;
    color: #bd3030;
}

/* Patient information grid */

.registration-patient-details {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 18px;
    padding-top: 20px;
}

.registration-detail {
    display: flex;
    align-items: flex-start;
    gap: 12px;
    min-width: 0;
}

.registration-detail > span {
    width: 37px;
    height: 37px;
    min-width: 37px;
    display: grid;
    place-items: center;
    border-radius: 10px;
    background: #edf7f1;
    font-size: 18px;
}

.registration-detail small {
    display: block;
    margin-bottom: 4px;
    color: #718278;
    font-size: 12px;
}

.registration-detail strong {
    display: block;
    color: #254638;
    font-size: 14px;
    font-weight: 600;
    overflow-wrap: anywhere;
}

.disease-detail {
    grid-column: 1 / -1;
    padding-top: 14px;
    border-top: 1px solid #e7eee9;
}

@keyframes registrationPop {
    from {
        opacity: 0;
        transform: translateY(9px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Mobile layout */

@media (max-width: 600px) {
    .registration-success-banner {
        padding: 14px;
        gap: 11px;
    }

    .registration-success-banner h3 {
        font-size: 16px;
    }

    .registration-patient-card {
        padding: 17px;
    }

    .registration-patient-name {
        font-size: 21px;
    }

    .registration-patient-details {
        grid-template-columns: 1fr;
        gap: 15px;
    }

    .disease-detail {
        grid-column: auto;
    }
}

@media (prefers-reduced-motion: reduce) {
    .registration-success-banner,
    .registration-patient-card {
        animation: none;
    }
}



/* =====================================
   PATIENT RECORDS PAGE
===================================== */

.st-key-patient-records-page {
    width: 100%;
}

.records-section-heading {
    display: flex;
    align-items: center;
    gap: 15px;
    margin-bottom: 22px;
}

.records-heading-icon {
    width: 48px;
    height: 48px;
    min-width: 48px;
    display: grid;
    place-items: center;
    background: #e8f5ef;
    border-radius: 13px;
    font-size: 23px;
}

.records-section-heading h3,
.records-list-heading h3 {
    margin: 0;
    color: #0b3b2e;
    font-size: 20px;
    font-weight: 750;
}

.records-section-heading p,
.records-list-heading p {
    margin: 5px 0 0;
    color: #718278;
    font-size: 13px;
}

.st-key-records-search-card {
    background: #ffffff;
    border: 1px solid #dceae2;
    border-radius: 16px;
    box-shadow: 0 5px 20px rgba(17, 70, 48, .05);
    padding: 22px;
    margin-top: 18px;
}

.st-key-records-search-card input {
    border-radius: 10px !important;
    border-color: #cbded2 !important;
}

.st-key-records-search-card input:focus {
    border-color: #16845b !important;
    box-shadow: 0 0 0 2px rgba(22, 132, 91, .12) !important;
}

.st-key-records-search-button button {
    background: #16845b !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    min-height: 43px;
    transition: all .2s ease;
}

.st-key-records-search-button button:hover {
    background: #0f6b49 !important;
    transform: translateY(-2px);
    box-shadow: 0 5px 12px rgba(22, 132, 91, .2);
}

.records-info {
    margin: 18px 0 30px;
    padding: 15px 18px;
    background: #edf7f1;
    border-left: 4px solid #16845b;
    border-radius: 10px;
    color: #24513d;
}

.records-info strong {
    font-size: 14px;
    color: #12633f;
}

.records-info p {
    margin: 6px 0 0;
    color: #587365;
    font-size: 13px;
    line-height: 1.6;
}

.records-list-heading {
    margin: 25px 0 15px;
}

.records-count {
    display: flex;
    align-items: center;
    gap: 13px;
    width: fit-content;
    min-width: 210px;
    padding: 13px 18px;
    margin-bottom: 18px;
    background: #eaf6ef;
    border: 1px solid #d5eade;
    border-radius: 12px;
}

.records-count > span {
    font-size: 25px;
}

.records-count strong {
    display: block;
    color: #12633f;
    font-size: 22px;
    line-height: 1.2;
}

.records-count small {
    color: #64796d;
    font-size: 11px;
}

.records-table-wrapper {
    width: 100%;
    overflow-x: auto;
    border: 1px solid #dce9e1;
    border-radius: 13px;
    background: #ffffff;
    box-shadow: 0 4px 15px rgba(17, 70, 48, .04);
}

.records-table {
    width: 100%;
    min-width: 850px;
    border-collapse: separate;
    border-spacing: 0;
    font-family: 'IBM Plex Sans', sans-serif;
}

.records-table thead th {
    padding: 15px 16px;
    background: #12633f;
    color: #ffffff;
    text-align: left;
    font-size: 12px;
    font-weight: 700;
    white-space: nowrap;
}

.records-table tbody td {
    padding: 14px 16px;
    border-bottom: 1px solid #edf1ee;
    color: #294438;
    font-size: 13px;
    vertical-align: middle;
}

.records-table tbody tr:nth-child(even) {
    background: #f5faf7;
}

.records-table tbody tr {
    transition: background .18s ease;
}

.records-table tbody tr:hover {
    background: #e8f5ef;
}

.records-table tbody tr:last-child td {
    border-bottom: none;
}

.records-priority {
    display: inline-block;
    padding: 5px 11px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 700;
    white-space: nowrap;
}

.records-priority.normal {
    background: #e1f4e8;
    color: #147344;
}

.records-priority.medium {
    background: #fff0d6;
    color: #a96308;
}

.records-priority.emergency {
    background: #ffe5e5;
    color: #bd3030;
}

.records-empty {
    padding: 45px 20px;
    text-align: center;
    background: #ffffff;
    border: 1px dashed #c9ddd0;
    border-radius: 15px;
}

.records-empty-icon {
    font-size: 38px;
    margin-bottom: 10px;
}

.records-empty h3 {
    color: #0b3b2e;
    font-size: 18px;
    margin: 0 0 7px;
}

.records-empty p {
    color: #718278;
    font-size: 13px;
    margin: 0;
}

@media (max-width: 600px) {
    .st-key-records-search-card {
        padding: 15px;
    }

    .records-section-heading h3,
    .records-list-heading h3 {
        font-size: 17px;
    }

    .records-count {
        width: 100%;
    }

    .records-table-wrapper {
        border-radius: 10px;
    }
}

</style>"""


# =========================================
# PAGE SUBTITLES
# =========================================

SUBTITLES = {
    "👤 Patient Registration": "Register a new hospital patient.",
    "📋 Patient Records": "Look up a record and review every registered patient.",
    "🚨 Emergency Patient Management": "The highest priority patient is treated first.",
    "🔢 Sorting Algorithms": "Sort the patient list with five different algorithms.",
}


# =========================================
# SIDEBAR LOGO
# =========================================

LOGO = (
    '<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
    '<path d="M50 5 L88 20 V48 C88 70 72 87 50 96 C28 87 12 70 12 48 V20 Z" '
    'fill="#e5f4ec" stroke="#2dd4a7" stroke-width="6"/>'
    '<rect x="42" y="25" width="16" height="50" rx="3" fill="#0f6b49"/>'
    '<rect x="25" y="42" width="50" height="16" rx="3" fill="#0f6b49"/>'
    '<circle cx="50" cy="50" r="7" fill="white"/></svg>'
)


# =========================================
# HELPER FUNCTIONS
# =========================================

def _e(value):
    return html.escape(
        str(value if value is not None else "")
    )


def apply_theme():
    st.markdown(
        CSS,
        unsafe_allow_html=True
    )


def render_brand():

    st.sidebar.markdown(
        f'<div class="brand">{LOGO}<div><b>MediCare</b>'
        '<span>Patient Management System</span></div></div>',
        unsafe_allow_html=True,
    )


def page_title(title):

    sub = SUBTITLES.get(title, "")

    st.markdown(
        f'<div class="pt">{_e(title)}</div>'
        + (
            f'<div class="ps">{_e(sub)}</div>'
            if sub else ""
        ),
        unsafe_allow_html=True,
    )


def patient_card(patient, position=None):

    crit = patient.get("priority") == "Emergency"

    pos = (
        f'<div class="pos">{position}</div>'
        if position else ""
    )

    st.markdown(
        f'<div class="pc{" crit" if crit else ""}">{pos}<div>'
        f'<div class="pn">{_e(patient.get("name"))}'
        f'<span class="chip {"c" if crit else "n"}">'
        f'{_e(patient.get("priority"))}</span></div>'
        f'<div class="pm"><span>ID {_e(patient.get("id"))}</span>'
        f'<span>{_e(patient.get("age"))} years</span>'
        f'<span>{_e(patient.get("gender"))}</span>'
        f'<span>{_e(patient.get("phone"))}</span></div>'
        f'<div class="pd">{_e(patient.get("disease"))}</div>'
        f'</div></div>',
        unsafe_allow_html=True,
    )



def show_table(rows):

    st.dataframe(
        rows,
        use_container_width=True,
        hide_index=True
    )


def dashboard_hero(total, waiting, emergency):

    path = "M0 40"

    for i in range(6):

        x = i * 200

        path += (
            f"H{x + 60}l10-8 10 8H{x + 100}l6 6 10-38 "
            f"10 46 8-14H{x + 160}l14-12 14 12H{x + 200}"
        )

    st.markdown(
        f'<div class="hero">'
        f'<div class="k">{date.today().strftime("%A, %d %B %Y")}</div>'
        '<div class="t">Hospital Dashboard</div>'
        f'<div class="l">{total} registered, {waiting} waiting, '
        f'{emergency} emergency.</div>'
        f'<svg class="ecg{" crit" if emergency else ""}" '
        f'viewBox="0 0 1200 80" preserveAspectRatio="none" '
        f'aria-hidden="true"><path d="{path}"/></svg></div>',
        unsafe_allow_html=True,
    )


def module_card(icon, name, text):

    st.markdown(
        f'<div class="mc"><i>{icon}</i>'
        f'<b>{_e(name)}</b><span>{_e(text)}</span></div>',
        unsafe_allow_html=True,
    )


def patient_records_table(patient_list):

    columns = [
        ("id", "Patient ID"),
        ("name", "Patient Name"),
        ("age", "Age"),
        ("gender", "Gender"),
        ("phone", "Phone"),
        ("disease", "Disease"),
        ("priority", "Priority")
    ]

    rows = []

    for patient in patient_list:

        priority = str(patient.get("priority", "Normal"))
        priority_class = {
            "Normal": "normal",
            "Medium": "medium",
            "Emergency": "emergency"
        }.get(priority, "normal")

        cells = ""

        for key, label in columns:

            value = html.escape(str(patient.get(key, "—")))

            if key == "priority":
                cells += (
                    f'<td><span class="records-priority {priority_class}">'
                    f'{value}</span></td>'
                )
            else:
                cells += f"<td>{value}</td>"

        rows.append(f"<tr>{cells}</tr>")

    headers = "".join(
        f"<th>{label}</th>" for key, label in columns
    )

    table_html = f"""
    <div class="records-table-wrapper">
        <table class="records-table">
            <thead>
                <tr>{headers}</tr>
            </thead>
            <tbody>
                {''.join(rows)}
            </tbody>
        </table>
    </div>
    """

    st.markdown(table_html, unsafe_allow_html=True)
