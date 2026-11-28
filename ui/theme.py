"""The 'old library' design system: tokens, Streamlit chrome overrides, components and animations (CSS only)."""
from __future__ import annotations

import streamlit as st

FONTS = (
    "https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,700;0,800;0,900;1,500;1,700"
    "&family=Lora:ital,wght@0,400;0,500;0,600;1,400&family=Special+Elite&display=swap"
)

CSS = r"""
@import url('%FONTS%');
:root{
  --parch:#f6efe0; --parch2:#efe5cf; --paper:#fbf7ec; --vellum:#e3d6b8; --ink:#2a2118; --ink2:#5b4d3b; --ink3:#8a7a62;
  --green:#1f4b3f; --green2:#2f6b58; --deep:#12302a; --ox:#7b2d2f; --brass:#b8904f; --brass2:#d9b877; --wood:#4a2c1d; --wood2:#6b4429; --navy:#243447;
  --display:'Playfair Display',Georgia,'Times New Roman',serif; --body:'Lora',Georgia,'Times New Roman',serif; --type:'Special Elite','Courier New',monospace;
  --shadow:0 1px 0 rgba(255,255,255,.7) inset,0 14px 34px -16px rgba(74,44,29,.45); --r:14px;
}

/* ============================================================ Streamlit chrome */
.stApp{
  background-color:var(--parch);
  background-image:
    radial-gradient(1100px 560px at 8% -8%, rgba(184,144,79,.14), transparent 62%),
    radial-gradient(900px 520px at 102% 0%, rgba(31,75,63,.09), transparent 58%),
    url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='180' height='180'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .36  0 0 0 0 .27  0 0 0 0 .16  0 0 0 .075 0'/></filter><rect width='100%25' height='100%25' filter='url(%23n)'/></svg>");
  color:var(--ink); font-family:var(--body);
}
[data-testid="stHeader"]{background:rgba(246,239,224,.9)!important;backdrop-filter:blur(10px);border-bottom:1px solid var(--vellum);box-shadow:0 6px 24px -18px rgba(74,44,29,.6)}
[data-testid="stDecoration"],footer{display:none!important}
[data-testid="stHeader"] img{max-height:2.4rem}
.stApp h1,.stApp h2,.stApp h3,.stApp h4{font-family:var(--display)!important;color:var(--deep);letter-spacing:-.01em}
.stApp .stMarkdown p,.stApp .stMarkdown li,.stApp label,.stApp [data-testid="stCaptionContainer"],.stApp .stTextInput input,.stApp .stTextArea textarea,.stApp .stSelectbox,.stApp .stNumberInput input{font-family:var(--body)!important}
.stApp .stMarkdown a{color:var(--ox);text-decoration-color:var(--brass);text-underline-offset:3px}
[data-testid="stMainBlockContainer"]{max-width:1180px;padding-top:3.4rem;padding-bottom:0}
::selection{background:var(--brass2);color:var(--deep)}

/* top navigation */
[data-testid="stHeader"] a,[data-testid="stHeader"] button{font-family:var(--body)!important}
[data-testid="stHeader"] [data-testid="stTopNavLink"],[data-testid="stHeader"] nav a{border-radius:999px;color:var(--ink2);font-weight:500;transition:background .25s,color .25s}
[data-testid="stHeader"] [data-testid="stTopNavLink"]:hover,[data-testid="stHeader"] nav a:hover{background:rgba(184,144,79,.18);color:var(--deep)}
[data-testid="stHeader"] [aria-current="page"],[data-testid="stHeader"] [data-testid="stTopNavLink"][aria-current="page"]{background:var(--green)!important;color:var(--parch)!important}
[data-testid="stHeader"] [aria-current="page"] *{color:var(--parch)!important}

/* buttons */
.stButton>button,.stDownloadButton>button,.stFormSubmitButton>button,[data-testid="stPageLink"] a{
  font-family:var(--body)!important;font-weight:600;border-radius:12px;border:1.5px solid var(--green);background:var(--paper);color:var(--green);
  transition:transform .2s ease,box-shadow .2s ease,background .2s ease,color .2s ease;box-shadow:0 2px 0 var(--green)}
.stButton>button:hover,.stFormSubmitButton>button:hover,[data-testid="stPageLink"] a:hover{transform:translateY(-2px);box-shadow:0 5px 0 var(--green);background:#fff;color:var(--green);border-color:var(--green)}
.stButton>button:active,[data-testid="stPageLink"] a:active{transform:translateY(1px);box-shadow:0 0 0 var(--green)}
.stButton>button[kind="primary"],.stFormSubmitButton>button[kind="primary"],.stButton>button[data-testid="stBaseButton-primary"]{background:var(--green);color:var(--parch);border-color:var(--deep);box-shadow:0 3px 0 var(--deep)}
.stButton>button[kind="primary"]:hover,.stButton>button[data-testid="stBaseButton-primary"]:hover{background:var(--green2);color:#fff;box-shadow:0 6px 0 var(--deep)}
.stButton>button p{font-family:var(--body)!important}

/* inputs */
.stApp [data-baseweb="input"],.stApp [data-baseweb="textarea"],.stApp [data-baseweb="select"]>div{background:var(--paper)!important;border-radius:10px!important;border:1.5px solid var(--vellum)!important}
.stApp [data-baseweb="input"]:focus-within,.stApp [data-baseweb="textarea"]:focus-within,.stApp [data-baseweb="select"]>div:focus-within{border-color:var(--brass)!important;box-shadow:0 0 0 3px rgba(184,144,79,.25)!important}
[data-testid="stFileUploaderDropzone"]{background:repeating-linear-gradient(135deg,var(--paper) 0 12px,#f7f0de 12px 24px)!important;border:2px dashed var(--brass)!important;border-radius:12px!important}
[data-testid="stChatInput"]{background:var(--paper)!important;border:1.5px solid var(--brass)!important;border-radius:14px!important;box-shadow:var(--shadow)}
[data-testid="stChatInput"] textarea{font-family:var(--body)!important}

/* tabs = card-index tabs */
[data-baseweb="tab-list"]{gap:6px;border-bottom:2px solid var(--vellum)}
[data-baseweb="tab"]{font-family:var(--display)!important;font-weight:700;background:transparent;border-radius:10px 10px 0 0;padding:.55rem 1.1rem;color:var(--ink2)}
[data-baseweb="tab"][aria-selected="true"]{background:var(--paper);color:var(--green);box-shadow:inset 0 3px 0 var(--brass)}
[data-baseweb="tab-highlight"]{background:var(--ox)!important;height:3px!important}
[data-baseweb="tab-border"]{display:none}

/* expanders, chat bubbles, status */
[data-testid="stExpander"] details{background:var(--paper);border:1.5px solid var(--vellum)!important;border-radius:12px;box-shadow:var(--shadow)}
[data-testid="stExpander"] summary{font-family:var(--body);font-weight:600;color:var(--green)}
[data-testid="stChatMessage"]{background:transparent;border-radius:16px;padding:.55rem .35rem}
[data-testid="stChatMessageAvatarUser"],[data-testid="stChatMessageAvatarAssistant"],[data-testid="stChatMessageAvatarCustom"]{background:var(--paper)!important;border:2px solid var(--brass);border-radius:50%}
[data-testid="stAlert"]{border-radius:12px;font-family:var(--body)}
[data-testid="stStatusWidget"],[data-testid="stSpinner"]{font-family:var(--body)}
div[data-testid="stForm"]{background:var(--paper);border:1.5px solid var(--vellum);border-radius:14px;box-shadow:var(--shadow)}
[data-testid="stPopoverBody"]{background:var(--paper);border:1.5px solid var(--brass)}
.stSlider [role="slider"]{background:var(--green)!important}

/* ============================================================ shared components */
.sl-eyebrow{font-family:var(--type);letter-spacing:.22em;text-transform:uppercase;font-size:.78rem;color:var(--ox);display:flex;align-items:center;gap:.7rem;margin:0 0 .6rem}
.sl-eyebrow::before{content:"";width:34px;height:2px;background:var(--brass)}
.sl-h2{font-family:var(--display);font-weight:800;font-size:clamp(1.9rem,3.4vw,2.7rem);line-height:1.12;color:var(--deep);margin:0 0 .6rem}
.sl-sub{font-size:1.08rem;line-height:1.7;color:var(--ink2);max-width:46rem;margin:0}
.sl-center{text-align:center}.sl-center .sl-eyebrow{justify-content:center}.sl-center .sl-sub{margin-inline:auto}
.sl-rule{height:14px;margin:1.2rem 0;background:
  radial-gradient(circle at 50% 50%,var(--brass) 0 3px,transparent 4px) center/14px 14px no-repeat,
  linear-gradient(90deg,transparent,var(--brass) 20%,var(--brass) 45%,transparent 45%,transparent 55%,var(--brass) 55%,var(--brass) 80%,transparent) center/100% 1.5px no-repeat}
.sl-ico{color:var(--brass)}

.sl-catalog{position:relative;background:
  linear-gradient(transparent 0 38px,#d9c9a6 38px 39px,transparent 39px),
  repeating-linear-gradient(transparent 0 25px,rgba(120,150,170,.28) 25px 26px),var(--paper);
  background-size:100% 100%,100% 100%,auto;border:1.5px solid var(--vellum);border-radius:10px;padding:.8rem 1rem 2.2rem;box-shadow:var(--shadow);font-family:var(--type);color:var(--ink)}
.sl-catalog::before{content:"";position:absolute;left:0;right:0;top:47px;height:1.5px;background:rgba(160,60,60,.45)}
.sl-catalog::after{content:"";position:absolute;left:50%;bottom:10px;width:13px;height:13px;margin-left:-6.5px;border-radius:50%;background:var(--parch);box-shadow:inset 0 2px 3px rgba(74,44,29,.45)}
.sl-catalog .top{display:flex;justify-content:space-between;align-items:baseline;gap:.6rem;font-size:.78rem;letter-spacing:.12em;text-transform:uppercase;color:var(--ox);height:30px}
.sl-catalog .title{font-size:1.02rem;color:var(--deep);margin:.9rem 0 .35rem;line-height:1.3;word-break:break-word}
.sl-catalog .body{font-size:.86rem;line-height:26px;color:var(--ink2)}
sup.sl-cite{display:inline-grid;place-items:center;min-width:1.35em;height:1.35em;margin:0 .12em;padding:0 .25em;border-radius:999px;background:var(--green);color:var(--parch);font:600 .68em/1 var(--type);vertical-align:.45em;animation:slPopIn .45s cubic-bezier(.3,1.6,.5,1) backwards}
@keyframes slPopIn{from{transform:scale(0)}to{transform:scale(1)}}

.sl-seal{display:inline-flex;align-items:center;gap:.55rem;padding:.3rem .8rem .3rem .4rem;border:2px solid var(--green2);border-radius:999px;color:var(--green);font:600 .8rem var(--type);letter-spacing:.06em;background:rgba(47,107,88,.07);transform:rotate(-1.5deg)}
.sl-seal i{display:grid;place-items:center;width:1.7rem;height:1.7rem;border-radius:50%;background:var(--green2);color:var(--parch);font-style:normal}
.sl-seal.warn{border-color:var(--ox);color:var(--ox);background:rgba(123,45,47,.06)}.sl-seal.warn i{background:var(--ox)}

.sl-paper{background:var(--paper);border:1.5px solid var(--vellum);border-radius:var(--r);padding:1.2rem 1.4rem;box-shadow:var(--shadow);line-height:1.75}
.sl-empty{display:flex;flex-direction:column;align-items:center;text-align:center;gap:.4rem;padding:2rem 1rem;border:2px dashed var(--brass2);border-radius:var(--r);background:rgba(251,247,236,.6)}
.sl-empty h4{margin:.2rem 0}.sl-empty p{color:var(--ink2);max-width:30rem;margin:0}
.sl-banner{position:relative;overflow:hidden;border-radius:18px;padding:1.6rem 1.8rem;margin:.2rem 0 1.4rem;background:linear-gradient(120deg,#173a31,#1f4b3f 60%,#2f6b58);color:var(--parch);box-shadow:var(--shadow)}
.sl-banner h1{font-family:var(--display)!important;color:#fff!important;font-size:clamp(1.8rem,3.4vw,2.6rem);margin:.1rem 0 .3rem;padding:0}
.sl-banner p{color:#e6dcc3;margin:0;max-width:44rem}
.sl-banner .sl-eyebrow{color:var(--brass2)}.sl-banner .sl-eyebrow::before{background:var(--brass2)}
.sl-banner svg.bg{position:absolute;right:-10px;top:-10px;width:230px;opacity:.16;color:var(--brass2)}

/* ============================================================ splash intro */
.sl-splash{position:fixed;inset:0;z-index:2147483000;display:grid;place-items:center;overflow:hidden;
  background:radial-gradient(ellipse at 50% 38%,#2f6b58 0%,#1f4b3f 36%,#12302a 100%);animation:slSplashOut .9s ease 3.5s forwards}
@keyframes slSplashOut{to{opacity:0;visibility:hidden;transform:scale(1.04)}}
.sl-splash-stage{display:flex;flex-direction:column;align-items:center;gap:16px;position:relative;z-index:2}
.sl-splash .sl-logo{width:min(40vw,190px);height:auto;filter:drop-shadow(0 18px 30px rgba(0,0,0,.45));animation:slFloat 4s ease-in-out infinite}
.sl-draw{stroke-dasharray:1;stroke-dashoffset:1;animation:slDraw 1.2s cubic-bezier(.6,.1,.2,1) forwards;animation-delay:var(--d,0s)}
@keyframes slDraw{to{stroke-dashoffset:0}}
.sl-pop{opacity:0;transform-box:fill-box;transform-origin:center;animation:slPop .65s cubic-bezier(.3,1.5,.5,1) forwards;animation-delay:var(--d,0s)}
@keyframes slPop{from{opacity:0;transform:scale(.6)}to{opacity:1;transform:scale(1)}}
.sl-ribbon{transform-origin:top center!important;animation-name:slDrop!important}
@keyframes slDrop{from{opacity:0;transform:translateY(-22px) scaleY(.4)}to{opacity:1;transform:none}}
.sl-splash-word{display:flex;font-family:var(--display);font-weight:900;font-size:clamp(2.6rem,7vw,4.4rem);color:var(--parch);letter-spacing:.01em;line-height:1}
.sl-splash-word span{opacity:0;transform:translateY(16px);animation:slLetter .55s ease forwards;animation-delay:calc(1.3s + var(--i)*.07s)}
.sl-splash-word span.b{color:var(--brass2);font-style:italic}
@keyframes slLetter{to{opacity:1;transform:none}}
.sl-splash-tag{font-family:var(--type);color:var(--brass2);letter-spacing:.2em;text-transform:uppercase;font-size:.85rem;opacity:0;animation:slFade .8s ease 2.1s forwards}
@keyframes slFade{to{opacity:1}}
.sl-splash-bar{width:190px;height:3px;background:rgba(246,239,224,.16);border-radius:3px;overflow:hidden;margin-top:6px}
.sl-splash-bar i{display:block;height:100%;width:0;background:linear-gradient(90deg,var(--brass),var(--brass2));animation:slBar 2.7s ease .4s forwards}
@keyframes slBar{to{width:100%}}
@keyframes slFloat{50%{transform:translateY(-8px)}}
.element-container:has(.sl-splash){position:absolute;height:0;margin:0}

/* ============================================================ ambient motion */
.sl-motes{position:absolute;inset:0;pointer-events:none;overflow:hidden}
.sl-motes i{position:absolute;bottom:-12px;left:var(--x);width:var(--s);height:var(--s);border-radius:50%;background:rgba(217,184,119,.65);box-shadow:0 0 8px rgba(217,184,119,.8);animation:slRise var(--t) linear var(--d) infinite}
@keyframes slRise{0%{transform:translate(0,0);opacity:0}10%{opacity:.9}90%{opacity:.5}100%{transform:translate(34px,-105vh);opacity:0}}
.sl-pull{animation:slPull 7s ease-in-out infinite}
@keyframes slPull{0%,55%,100%{transform:translateY(0)}65%,85%{transform:translateY(-16px)}}
.sl-scan{animation:slScan 9s ease-in-out infinite alternate}
@keyframes slScan{from{transform:translate(95px,205px) rotate(-6deg)}50%{transform:translate(270px,196px) rotate(4deg)}to{transform:translate(450px,208px) rotate(-3deg)}}
.sl-glow{animation:slGlow 3.2s ease-in-out infinite alternate}
@keyframes slGlow{from{opacity:.55}to{opacity:1}}
.sl-sway{animation:slSway 5s ease-in-out infinite alternate}
@keyframes slSway{from{transform:rotate(-2.5deg)}to{transform:rotate(3deg)}}
.sl-bookshelf{width:100%;height:auto;filter:drop-shadow(0 30px 40px rgba(0,0,0,.45));animation:slFloat 7s ease-in-out infinite}
.sl-flow{animation:slDash 1.4s linear infinite}.sl-flow2{animation:slDash 1.2s linear infinite}
@keyframes slDash{to{stroke-dashoffset:-28}}
.sl-station .sl-ping{transform-box:fill-box;transform-origin:center;animation:slPing 5s ease-out infinite;animation-delay:calc(var(--i)*1s);opacity:0}
@keyframes slPing{0%{transform:scale(1);opacity:.9}18%,100%{transform:scale(1.5);opacity:0}}

@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{animation-duration:.01ms!important;animation-iteration-count:1!important;animation-delay:0s!important;transition:none!important}
  .sl-splash{display:none}
}
"""

CSS_HOME = r"""
/* ============================================================ HOME */
.stApp:has(.sl-home-marker) [data-testid="stMainBlockContainer"]{max-width:100%!important;padding:0!important}
.stApp:has(.sl-home-marker) [data-testid="stMainBlockContainer"]>[data-testid="stVerticalBlock"]{gap:0}
.sl-home-marker{display:none}
.element-container:has(.sl-home-marker){display:none}

.st-key-hero{position:relative;overflow:hidden;color:var(--parch);
  padding:calc(3.75rem + 3.2rem) max(1.5rem,calc((100vw - 1180px)/2)) 7.5rem;
  background:radial-gradient(900px 520px at 78% 30%,rgba(217,184,119,.22),transparent 62%),
    radial-gradient(700px 400px at 0% 100%,rgba(47,107,88,.55),transparent 65%),
    linear-gradient(165deg,#173a31 0%,#12302a 55%,#0c2220 100%)}
.st-key-hero::before{content:"";position:absolute;inset:0;opacity:.07;background:repeating-linear-gradient(90deg,#fff 0 2px,transparent 2px 46px)}
.st-key-hero .stElementContainer,.st-key-hero [data-testid="stVerticalBlock"]{position:static}
.st-key-hero [data-testid="stHorizontalBlock"]{position:relative;z-index:2}
.st-key-hero .stMarkdown h1.sl-h1,.st-key-hero h1.sl-h1{color:#fff!important}
.st-key-hero .stMarkdown h1.sl-h1 em{color:var(--brass2)!important}
.st-key-hero .stMarkdown p.sl-lede{color:#e6dcc3!important}
.sl-hero-copy .sl-eyebrow{color:var(--brass2)}.sl-hero-copy .sl-eyebrow::before{background:var(--brass2)}
.sl-h1{font-family:var(--display);font-weight:900;font-size:clamp(2.5rem,5.4vw,4.3rem);line-height:1.04;letter-spacing:-.02em;color:#fff;margin:.2rem 0 1.1rem}
.sl-h1 em{font-style:italic;color:var(--brass2);position:relative;white-space:nowrap}
.sl-h1 em::after{content:"";position:absolute;left:0;right:0;bottom:-.06em;height:.1em;background:var(--brass);border-radius:4px;transform-origin:left;animation:slUnderline 1.1s cubic-bezier(.6,.1,.2,1) 4s backwards}
@keyframes slUnderline{from{transform:scaleX(0)}}
.sl-lede{font-size:1.18rem;line-height:1.75;color:#e6dcc3;max-width:36rem;margin:0 0 1.4rem}
.sl-hero-copy>*{animation:slUp .9s cubic-bezier(.2,.7,.2,1) backwards}
.sl-hero-copy>*:nth-child(1){animation-delay:3.7s}.sl-hero-copy>*:nth-child(2){animation-delay:3.85s}.sl-hero-copy>*:nth-child(3){animation-delay:4s}.sl-hero-copy>*:nth-child(4){animation-delay:4.15s}
@keyframes slUp{from{opacity:0;transform:translateY(26px)}}
.sl-trust{display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1.3rem}
.sl-trust span{font:.76rem var(--type);letter-spacing:.08em;text-transform:uppercase;padding:.35rem .75rem;border:1px solid rgba(217,184,119,.55);border-radius:999px;color:var(--brass2);background:rgba(0,0,0,.18)}
.st-key-hero [data-testid="stPageLink"] a{background:var(--brass2);color:var(--deep);border-color:#8d6a31;box-shadow:0 4px 0 #8d6a31;padding:.7rem 1.3rem;font-size:1.02rem}
.st-key-hero [data-testid="stPageLink"] a:hover{background:#ecd29a;color:var(--deep);box-shadow:0 7px 0 #8d6a31}
.st-key-hero .st-key-cta_secondary [data-testid="stPageLink"] a,.st-key-hero .st-key-cta_secondary [data-testid="stPageLink"] a *{color:var(--parch)!important}
.st-key-hero .st-key-cta_secondary [data-testid="stPageLink"] a{background:transparent;color:var(--parch);border-color:rgba(246,239,224,.7);box-shadow:0 4px 0 rgba(246,239,224,.25)}
.st-key-hero .st-key-cta_secondary [data-testid="stPageLink"] a:hover{background:rgba(246,239,224,.1);color:#fff}
.sl-edge{position:absolute;left:0;right:0;bottom:-1px;width:100%;height:70px;z-index:1;display:block}
.sl-edge-wrap{position:absolute;left:0;right:0;bottom:-1px;height:70px;z-index:1;pointer-events:none}

.sl-marquee{background:var(--wood);border-block:3px solid var(--brass);overflow:hidden;white-space:nowrap;padding:.85rem 0;position:relative;box-shadow:inset 0 8px 14px -8px rgba(0,0,0,.6)}
.sl-marquee-track{display:inline-flex;gap:2.4rem;animation:slMarquee 38s linear infinite;padding-left:2.4rem}
.sl-marquee:hover .sl-marquee-track{animation-play-state:paused}
.sl-marquee span{display:inline-flex;align-items:center;gap:.7rem;font:1rem var(--type);letter-spacing:.14em;text-transform:uppercase;color:var(--brass2)}
.sl-marquee svg{color:var(--brass2)}
.sl-marquee b{color:var(--ox);filter:brightness(1.8)}
@keyframes slMarquee{to{transform:translateX(-50%)}}

.sl-sec{padding:5rem max(1.5rem,calc((100vw - 1180px)/2))}
.sl-sec.alt{background:linear-gradient(180deg,rgba(239,229,207,.75),rgba(239,229,207,.35))}
.sl-features{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:1.4rem;margin-top:2.6rem}
.sl-card{position:relative;background:var(--paper);border:1.5px solid var(--vellum);border-radius:16px;padding:1.5rem 1.5rem 1.7rem;box-shadow:var(--shadow);transition:transform .35s cubic-bezier(.2,.8,.2,1),box-shadow .35s;overflow:hidden}
.sl-card:hover{transform:translateY(-8px) rotate(-.6deg);box-shadow:0 26px 44px -22px rgba(74,44,29,.6)}
.sl-card::before{content:"";position:absolute;left:0;top:0;bottom:0;width:6px;background:linear-gradient(var(--brass2),var(--brass))}
.sl-card .no{font:.74rem var(--type);letter-spacing:.2em;color:var(--ox);text-transform:uppercase}
.sl-card .ico{display:grid;place-items:center;width:58px;height:58px;border-radius:14px;background:var(--green);color:var(--brass2);margin:.7rem 0 .9rem;transition:transform .5s cubic-bezier(.3,1.5,.5,1)}
.sl-card:hover .ico{transform:rotate(-8deg) scale(1.08)}
.sl-card h3{font-size:1.35rem;margin:0 0 .45rem;padding:0}
.sl-card p{margin:0;color:var(--ink2);line-height:1.7;font-size:1rem}
@supports (animation-timeline:view()){
  .sl-reveal{animation:slReveal linear both;animation-timeline:view();animation-range:entry 0% entry 42%}
  @keyframes slReveal{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}
}

.sl-demo{display:grid;grid-template-columns:1fr 1.15fr;gap:3rem;align-items:center}
@media (max-width:900px){.sl-demo{grid-template-columns:1fr}}
.sl-demo ul{list-style:none;padding:0;margin:1.4rem 0 0;display:grid;gap:.9rem}
.sl-demo li{display:flex;gap:.8rem;align-items:flex-start;color:var(--ink2);line-height:1.6}
.sl-demo li svg{flex:none;margin-top:.15rem}
.sl-chat{background:var(--paper);border:1.5px solid var(--vellum);border-radius:20px;padding:1.2rem;box-shadow:0 30px 50px -28px rgba(74,44,29,.65);position:relative;overflow:hidden;animation:slCycle 18s ease-in-out infinite}
@keyframes slCycle{0%{opacity:0;transform:translateY(14px)}3%,93%{opacity:1;transform:none}98%,100%{opacity:0;transform:translateY(-8px)}}
.sl-chat .bar{display:flex;gap:6px;margin-bottom:1rem}.sl-chat .bar i{width:10px;height:10px;border-radius:50%;background:var(--vellum)}
.sl-chat .bar i:nth-child(1){background:#c96a5a}.sl-chat .bar i:nth-child(2){background:var(--brass2)}.sl-chat .bar i:nth-child(3){background:#7aa57a}
.sl-q{font:1rem var(--type);color:var(--deep);background:var(--parch2);border-radius:14px 14px 4px 14px;padding:.7rem 1rem;margin-left:auto;width:max-content;max-width:100%;border:1px solid var(--vellum)}
.sl-q span{display:inline-block;overflow:hidden;white-space:nowrap;vertical-align:bottom;border-right:2px solid var(--ox);width:0;animation:slType 18s steps(46,end) infinite}
@keyframes slType{0%{width:0}14%{width:46ch;border-color:var(--ox)}15%,100%{width:46ch;border-color:transparent}}
.sl-a{margin-top:1rem;line-height:1.75;color:var(--ink);opacity:0;animation:slAns 18s ease infinite}
@keyframes slAns{0%,17%{opacity:0;transform:translateY(10px)}22%,100%{opacity:1;transform:none}}
.sl-a sup.sl-cite{animation:none;opacity:0;animation:slChip 18s ease infinite}
.sl-a sup.sl-cite:nth-of-type(2){animation-delay:.45s}
@keyframes slChip{0%,24%{opacity:0;transform:scale(0)}28%,100%{opacity:1;transform:scale(1)}}
.sl-cards-mini{display:grid;grid-template-columns:1fr 1fr;gap:.8rem;margin-top:1rem;opacity:0;animation:slAns2 18s ease infinite}
@keyframes slAns2{0%,30%{opacity:0;transform:translateY(14px)}36%,100%{opacity:1;transform:none}}
.sl-cards-mini .sl-catalog{padding:.5rem .7rem 1.7rem;font-size:.82rem}
.sl-cards-mini .sl-catalog .title{margin:.55rem 0 .2rem;font-size:.9rem}
.sl-cards-mini .sl-catalog .body{font-size:.78rem;line-height:22px}

.sl-pipe-sec{background:linear-gradient(165deg,#173a31,#12302a 60%,#0c2220);color:var(--parch);position:relative;overflow:hidden}
.sl-pipe-sec .sl-h2{color:#fff}.sl-pipe-sec .sl-sub{color:#d9cdb0}.sl-pipe-sec .sl-eyebrow{color:var(--brass2)}.sl-pipe-sec .sl-eyebrow::before{background:var(--brass2)}
.sl-pipeline{width:100%;height:auto;margin-top:2.4rem;overflow:visible}

.st-key-cta{position:relative;overflow:hidden;padding:5rem max(1.5rem,calc((100vw - 1180px)/2));background:linear-gradient(135deg,#ecd29a,#d9b877 45%,#b8904f)}
.st-key-cta .sl-h2{color:var(--deep)}.st-key-cta .sl-sub{color:#3b2c1a}.st-key-cta .sl-eyebrow{color:var(--ox)}.st-key-cta .sl-eyebrow::before{background:var(--ox)}
.st-key-cta [data-testid="stPageLink"] a,.st-key-cta [data-testid="stPageLink"] a *{color:var(--parch)!important}
.st-key-cta [data-testid="stPageLink"]{margin-top:.8rem}
.st-key-cta [data-testid="stPageLink"] a{background:var(--green);color:var(--parch);border-color:var(--deep);box-shadow:0 4px 0 var(--deep);padding:.7rem 1.3rem}
.st-key-cta [data-testid="stPageLink"] a:hover{background:var(--green2);color:#fff;box-shadow:0 7px 0 var(--deep)}
.sl-libcard{position:relative;max-width:410px;margin:0 auto;background:linear-gradient(160deg,#fbf7ec,#efe5cf);border:2px solid #8d6a31;border-radius:16px;padding:1.2rem 1.4rem 1.3rem;box-shadow:0 30px 50px -24px rgba(40,24,10,.7);transform:rotate(3deg);transition:transform .5s cubic-bezier(.2,.8,.2,1);font-family:var(--type);color:var(--ink)}
.sl-libcard:hover{transform:rotate(0) scale(1.03)}
.sl-libcard .hd{display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid var(--green);padding-bottom:.6rem;margin-bottom:.8rem}
.sl-libcard .hd b{font:800 1.15rem var(--display);color:var(--green)}.sl-libcard .hd small{letter-spacing:.2em;font-size:.68rem;color:var(--ox)}
.sl-libcard .row{display:flex;justify-content:space-between;gap:1rem;font-size:.86rem;padding:.28rem 0;border-bottom:1px dotted #c9b88f}
.sl-libcard .row span:first-child{color:var(--ink3);text-transform:uppercase;letter-spacing:.1em;font-size:.72rem}
.sl-libcard .stamp{position:absolute;right:12px;bottom:14px;border:3px solid var(--ox);color:var(--ox);padding:.18rem .6rem;border-radius:6px;transform:rotate(-12deg);font-size:.82rem;letter-spacing:.15em;opacity:.85;animation:slStamp 1.2s cubic-bezier(.3,1.6,.5,1) 1s backwards}
@keyframes slStamp{from{transform:rotate(-12deg) scale(2.4);opacity:0}}
.sl-libcard .bc{margin-top:.9rem;display:flex;justify-content:flex-start}
.sl-social{display:flex;flex-wrap:wrap;gap:.8rem;margin-top:1.4rem}
.sl-social a,.sl-footer .sl-social a{display:inline-flex;align-items:center;gap:.6rem;padding:.65rem 1.1rem;border-radius:12px;border:1.5px solid currentColor;font:600 .98rem var(--body);text-decoration:none!important;transition:transform .25s,box-shadow .25s,background .25s}
.sl-social a:hover{transform:translateY(-3px);box-shadow:0 8px 0 -2px rgba(0,0,0,.25)}
.sl-social a.gh{color:#fff!important;background:#24292f;border-color:#24292f}.sl-social a.li{color:#fff!important;background:#0a66c2;border-color:#0a66c2}
.sl-social a.ghost{color:var(--parch)!important;background:transparent;border-color:rgba(246,239,224,.45)}.sl-social a.ghost:hover{background:rgba(246,239,224,.1)}
"""

CSS_ROOM = r"""
/* ============================================================ READING ROOM / OTHER PAGES */
.sl-spines-wrap{margin:.4rem 0 1rem}
.sl-spines{display:flex;align-items:flex-end;gap:3px;min-height:178px;padding:16px 16px 0;border-radius:12px 12px 0 0;overflow-x:auto;overflow-y:hidden;
  background:linear-gradient(180deg,#3a2415,#241509);box-shadow:inset 0 14px 22px -10px rgba(0,0,0,.65)}
.sl-spine{flex:none;position:relative;width:38px;height:var(--h);display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:8px 0 10px;border-radius:3px 3px 0 0;background:var(--c);
  box-shadow:inset -5px 0 7px rgba(0,0,0,.28),inset 3px 0 0 rgba(255,255,255,.14);transition:transform .3s cubic-bezier(.3,1.5,.5,1);animation:slBookIn .7s cubic-bezier(.2,.9,.3,1.2) backwards;animation-delay:calc(var(--i)*.09s)}
.sl-spine:hover{transform:translateY(-12px)}
.sl-spine::before,.sl-spine::after{content:"";position:absolute;left:0;right:0;height:3px;background:var(--brass2);opacity:.7}.sl-spine::before{top:30px}.sl-spine::after{bottom:30px}
.sl-spine .t{font:.58rem var(--type);letter-spacing:.06em;color:var(--deep);background:var(--brass2);border-radius:3px;padding:2px 3px}
.sl-spine b{writing-mode:vertical-rl;font:600 .74rem var(--body);color:#f6efe0;max-height:calc(var(--h) - 82px);overflow:hidden;text-overflow:ellipsis;white-space:nowrap;margin:auto 0}
@keyframes slBookIn{from{opacity:0;transform:translateY(-40px) rotate(8deg)}}
.sl-plank{height:16px;border-radius:0 0 8px 8px;background:linear-gradient(180deg,#8a5a36,#4a2c1d);box-shadow:0 10px 18px -8px rgba(74,44,29,.7)}
.sl-shelf-meta{display:flex;justify-content:space-between;font:.78rem var(--type);letter-spacing:.08em;color:var(--ink3);text-transform:uppercase;margin-top:.6rem}
.sl-section-t{display:flex;align-items:center;gap:.6rem;font:800 1.35rem var(--display);color:var(--deep);margin:.2rem 0 .5rem}
.sl-section-t svg{color:var(--brass)}

.sl-loader{display:flex;align-items:center;gap:1.1rem;padding:.6rem 0;color:var(--ink2);font-style:italic}
.sl-book3d{position:relative;width:64px;height:44px;perspective:300px;flex:none}
.sl-book3d .cover{position:absolute;inset:0;background:var(--green);border-radius:3px 6px 6px 3px;box-shadow:0 6px 10px -4px rgba(0,0,0,.5)}
.sl-book3d .pg{position:absolute;left:50%;top:3px;width:29px;height:38px;background:var(--paper);border:1px solid var(--vellum);transform-origin:left center;border-radius:0 3px 3px 0;animation:slFlip 1.5s ease-in-out infinite;animation-delay:calc(var(--k)*.25s)}
@keyframes slFlip{0%{transform:rotateY(0)}45%,100%{transform:rotateY(-170deg)}}

.sl-flipgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:1rem;margin-top:.8rem}
.sl-flip{perspective:900px;height:150px;cursor:pointer;animation:slBookIn .6s ease backwards;animation-delay:calc(var(--i)*.06s)}
.sl-flip-in{position:relative;width:100%;height:100%;transition:transform .7s cubic-bezier(.3,1.3,.4,1);transform-style:preserve-3d}
.sl-flip:hover .sl-flip-in,.sl-flip:focus .sl-flip-in{transform:rotateY(180deg)}
.sl-flip .f,.sl-flip .b{position:absolute;inset:0;backface-visibility:hidden;border-radius:14px;padding:1rem;display:flex;align-items:center;justify-content:center;text-align:center;box-shadow:var(--shadow)}
.sl-flip .f{background:var(--paper);border:1.5px solid var(--vellum);font:700 1.05rem var(--display);color:var(--deep)}
.sl-flip .f::after{content:"hover / tap to flip";position:absolute;bottom:8px;font:.62rem var(--type);letter-spacing:.14em;text-transform:uppercase;color:var(--ink3)}
.sl-flip .b{background:var(--green);color:var(--parch);transform:rotateY(180deg);font-size:.93rem;line-height:1.55}

.sl-q-ok,.sl-q-bad{border-radius:10px;padding:.7rem .9rem;margin:.3rem 0 1rem;font-size:.95rem;line-height:1.6}
.sl-q-ok{background:rgba(47,107,88,.12);border-left:5px solid var(--green2)}.sl-q-bad{background:rgba(123,45,47,.1);border-left:5px solid var(--ox)}
.sl-score{display:flex;align-items:center;gap:1rem;font:800 1.5rem var(--display);color:var(--deep)}
.sl-score small{font:.9rem var(--body);color:var(--ink2)}

.sl-detail{background:var(--paper);border:1.5px solid var(--vellum);border-radius:14px;margin:.7rem 0;box-shadow:var(--shadow);overflow:hidden}
.sl-detail summary{cursor:pointer;list-style:none;display:flex;align-items:center;gap:.9rem;padding:1rem 1.2rem;font:700 1.15rem var(--display);color:var(--deep)}
.sl-detail summary::-webkit-details-marker{display:none}
.sl-detail summary::after{content:"+";margin-left:auto;font:400 1.6rem var(--body);color:var(--brass);transition:transform .3s}
.sl-detail[open] summary::after{transform:rotate(45deg)}
.sl-detail summary:hover{background:rgba(184,144,79,.1)}
.sl-detail .in{padding:0 1.4rem 1.3rem 3.6rem;color:var(--ink2);line-height:1.75}
.sl-detail code,.sl-code{font-family:var(--type);background:var(--parch2);border:1px solid var(--vellum);border-radius:6px;padding:.1rem .4rem;font-size:.88em;color:var(--ox)}
.sl-lanes{width:100%;height:auto}
.sl-diagram{background:var(--paper);border:1.5px solid var(--vellum);border-radius:18px;padding:1.4rem;box-shadow:var(--shadow)}
.sl-table{width:100%;border-collapse:collapse;font-size:.95rem}
.sl-table th{font:.74rem var(--type);letter-spacing:.14em;text-transform:uppercase;text-align:left;color:var(--ox);padding:.55rem .7rem;border-bottom:2px solid var(--brass)}
.sl-table td{padding:.55rem .7rem;border-bottom:1px dotted #c9b88f;font-family:var(--type);color:var(--ink)}
.sl-table tr:hover td{background:rgba(184,144,79,.1)}
.sl-badges{display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1rem}
.sl-badges span{font:.82rem var(--type);padding:.4rem .85rem;border-radius:8px;background:var(--green);color:var(--parch);letter-spacing:.04em;transition:transform .25s}
.sl-badges span:hover{transform:translateY(-3px) rotate(-2deg);background:var(--ox)}
.sl-two{display:grid;grid-template-columns:1.2fr 1fr;gap:3rem;align-items:center}
@media (max-width:900px){.sl-two{grid-template-columns:1fr}}
.sl-about-hero{padding:1.2rem 0 2.6rem}
.sl-steps{counter-reset:s;display:grid;gap:1rem;margin:1.2rem 0 0;padding:0;list-style:none}
.sl-steps li{counter-increment:s;display:flex;gap:1rem;align-items:flex-start;background:var(--paper);border:1.5px solid var(--vellum);border-radius:12px;padding:.9rem 1.1rem;box-shadow:var(--shadow);color:var(--ink2);line-height:1.6}
.sl-steps li::before{content:counter(s);flex:none;display:grid;place-items:center;width:2rem;height:2rem;border-radius:50%;background:var(--ox);color:var(--parch);font:1rem var(--type)}

[class*="st-key-paper"]{background:var(--paper);border:1.5px solid var(--vellum);border-radius:var(--r);padding:1.2rem 1.5rem;box-shadow:var(--shadow);margin-top:1rem}

/* ============================================================ footer */
.sl-footer{position:relative;margin-top:4.5rem;color:#e6dcc3;background:linear-gradient(180deg,#3a2415,#241509);border-top:6px solid var(--brass);
  padding:3rem max(1.5rem,calc((100vw - 1180px)/2)) 2rem;width:100vw;left:50%;margin-left:-50vw;box-sizing:border-box}
.stApp:has(.sl-home-marker) .sl-footer{margin-top:0}
.sl-footer .grid{display:grid;grid-template-columns:1.4fr 1fr;gap:2rem;align-items:center}
@media (max-width:800px){.sl-footer .grid{grid-template-columns:1fr}}
.sl-footer .brand{display:flex;align-items:center;gap:.9rem;font:800 1.8rem var(--display);color:#fff}
.sl-footer .brand em{color:var(--brass2)}
.sl-footer .brand svg{width:54px;height:54px}
.sl-footer p{color:#cdbf9e;max-width:30rem;margin:.7rem 0 0;line-height:1.7}
.sl-footer .small{margin-top:2rem;padding-top:1rem;border-top:1px solid rgba(217,184,119,.3);font:.8rem var(--type);letter-spacing:.06em;color:#a89874;display:flex;justify-content:space-between;flex-wrap:wrap;gap:.5rem}
.sl-footer .sl-social{justify-content:flex-end}
@media (max-width:800px){.sl-footer .sl-social{justify-content:flex-start}}

/* ---- force the light library palette even when the browser/OS prefers dark ---- */
:root,html,body,.stApp{color-scheme:light!important}
[data-testid="stHeader"] [data-testid="stTopNavLink"],[data-testid="stHeader"] nav a,[data-testid="stHeader"] nav a *,[data-testid="stHeader"] nav button,[data-testid="stHeader"] nav button *{color:#3d2f22!important}
[data-testid="stHeader"] nav a[aria-current="page"],[data-testid="stHeader"] nav a[aria-current="page"] *,[data-testid="stHeader"] nav a[aria-current="page"] span,[data-testid="stHeader"] [aria-current="page"],[data-testid="stHeader"] [aria-current="page"] *{color:#f6efe0!important;fill:#f6efe0!important}
[data-testid="stHeader"] [data-testid="stToolbar"] *,[data-testid="stHeader"] [data-testid="stMainMenu"] *{color:#3d2f22!important}
.stApp .stButton>button,.stApp .stDownloadButton>button,.stApp .stFormSubmitButton>button,.stApp [data-testid="stPopover"]>button,.stApp [data-testid="stBaseButton-secondary"],.stApp [data-testid="stBaseButton-secondaryFormSubmit"],.stApp [data-testid="stFileUploaderDropzone"] button{background:#fbf6ea!important;color:#1f4b3f!important;border:1.5px solid #1f4b3f!important}
.stApp .stButton>button *,.stApp [data-testid="stPopover"]>button *,.stApp [data-testid="stFileUploaderDropzone"] button *{color:#1f4b3f!important;fill:#1f4b3f!important}
.stApp .stButton>button:hover,.stApp [data-testid="stPopover"]>button:hover,.stApp [data-testid="stFileUploaderDropzone"] button:hover{background:#fff!important}
.stApp [data-testid="stBaseButton-primary"],.stApp [data-testid="stBaseButton-primaryFormSubmit"],.stApp .stButton>button[kind="primary"]{background:#1f4b3f!important;color:#f6efe0!important;border-color:#12302a!important}
.stApp .stButton>button[kind="primary"] *,.stApp .stButton>button[kind="primary"] p,.stApp .stFormSubmitButton>button[kind="primary"] *,.stApp [data-testid="stBaseButton-primary"] *,.stApp [data-testid="stBaseButton-primaryFormSubmit"] *{color:#f6efe0!important}
.stApp button:disabled{opacity:.55!important;cursor:not-allowed}
.stApp [data-testid="stFileUploaderDropzone"],.stApp [data-testid="stFileUploaderDropzone"] *:not(button):not(button *){color:#5a4a3a!important}
.stApp [data-testid="stChatInput"],.stApp [data-testid="stChatInput"]>div,.stApp [data-testid="stChatInput"] [data-baseweb],.stApp [data-testid="stChatInput"] textarea{background:#fbf6ea!important;color:#2a2118!important;-webkit-text-fill-color:#2a2118!important;caret-color:#1f4b3f}
.stApp [data-testid="stChatInput"] textarea::placeholder{color:#8a7a68!important;-webkit-text-fill-color:#8a7a68!important}
.stApp [data-testid="stChatInput"] button{background:#1f4b3f!important}
.stApp [data-testid="stChatInput"] button svg{fill:#f6efe0!important;color:#f6efe0!important}
.stApp input,.stApp textarea,.stApp [data-baseweb="select"] *{color:#2a2118!important;-webkit-text-fill-color:#2a2118!important}
.stApp input::placeholder,.stApp textarea::placeholder{color:#8a7a68!important;-webkit-text-fill-color:#8a7a68!important}
[data-baseweb="popover"] *,[data-baseweb="menu"] *,[data-testid="stPopoverBody"],[data-testid="stPopoverBody"] *{color:#2a2118}
[data-baseweb="popover"] [role="listbox"],[data-baseweb="menu"],[data-testid="stPopoverBody"]{background:#fbf6ea!important}
.stApp [data-testid="stExpander"] summary,.stApp [data-testid="stExpander"] summary *{color:#1f4b3f!important}
.stApp [data-baseweb="tab"]{color:#3d2f22!important}
.stApp [data-baseweb="tab"][aria-selected="true"]{color:#1f4b3f!important}
.stApp [data-testid="stSegmentedControl"] button{color:#1f4b3f!important}
"""


def inject_theme() -> None:
    css = (CSS + CSS_HOME + CSS_ROOM).replace("%FONTS%", FONTS)
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
