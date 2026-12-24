import inspect
import io
import tempfile
import time
from pathlib import Path
from PIL import Image
import streamlit as st
import streamlit.components.v1 as components

# ==========================================
# NASTAVENÍ
# ==========================================
BASE_DIR = Path(__file__).parent
VOUCHER_PATH = BASE_DIR / "voucher.png"
VIDEO_PATH = BASE_DIR / "lektorka.mp4"
DOWNLOAD_NAME = "darkovy_poukaz_tanec.png"

st.set_page_config(
    page_title="💌",
    page_icon="💌",
    layout="centered",
)

BUTTON_KWARGS = (
    {"use_container_width": True}
    if "use_container_width" in inspect.signature(st.button).parameters
    else {}
)
DOWNLOAD_KWARGS = (
    {"use_container_width": True}
    if "use_container_width" in inspect.signature(st.download_button).parameters
    else {}
)


def get_gift_component():
    """Mikro-komponenta: klikatelné jsou mašle, víko i tělo krabice; reaguje celý dárek."""
    if not hasattr(st, "_gift_component_all_parts_v3"):
        comp_dir = Path(tempfile.gettempdir()) / "streamlit_gift_component_all_parts_v3"
        comp_dir.mkdir(parents=True, exist_ok=True)
        index_html = comp_dir / "index.html"
        index_html.write_text(
            """<!doctype html>
<html>
<head>
<meta charset="utf-8" />
<style>
  html, body {
    margin: 0;
    padding: 0;
    background: transparent;
    display: flex;
    align-items: center;
    justify-content: center;
    height: 100%;
    overflow: hidden;
    font-family: system-ui, -apple-system, sans-serif;
  }

  @keyframes idleFloat {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-6px); }
  }

  @keyframes bodyHit1 {
    0%   { transform: translate(0, 0) scale(1, 1) rotate(0deg); }
    20%  { transform: translate(-10px, 6px) scale(1.14, 0.84) rotate(-7deg); }
    45%  { transform: translate(10px, -18px) scale(0.92, 1.12) rotate(7deg); }
    70%  { transform: translate(-5px, -4px) scale(1.05, 0.96) rotate(-3deg); }
    100% { transform: translate(0, -6px) scale(1.03, 1.03) rotate(-2deg); }
  }

  @keyframes bodyHit2 {
    0%   { transform: translate(0, -6px) scale(1.03, 1.03) rotate(-2deg); }
    20%  { transform: translate(14px, 8px) scale(1.18, 0.80) rotate(9deg); }
    45%  { transform: translate(-14px, -24px) scale(0.90, 1.16) rotate(-9deg); }
    70%  { transform: translate(6px, -10px) scale(1.08, 0.94) rotate(4deg); }
    100% { transform: translate(0, -12px) scale(1.06, 1.05) rotate(3deg); }
  }

  @keyframes lidLift1 {
    0%   { transform: translateY(0) rotate(0deg); }
    50%  { transform: translate(-8px, -18px) rotate(-9deg); }
    100% { transform: translate(-4px, -10px) rotate(-4deg); }
  }

  @keyframes lidLift2 {
    0%   { transform: translate(-4px, -10px) rotate(-4deg); }
    50%  { transform: translate(12px, -34px) rotate(14deg); }
    100% { transform: translate(6px, -22px) rotate(8deg); }
  }

  @keyframes shockwave {
    0%   { transform: translate(-50%, -50%) scale(0.3); opacity: 0.9; }
    100% { transform: translate(-50%, -50%) scale(2.3); opacity: 0; }
  }

  .wrap {
    position: relative;
    padding-top: 76px;
    display: flex;
    align-items: center;
    justify-content: center;
    animation: idleFloat 2.4s ease-in-out infinite;
  }
  .wrap.no-idle {
    animation: none;
  }

  .ring {
    position: absolute;
    top: 62%;
    left: 50%;
    width: 140px;
    height: 140px;
    border-radius: 999px;
    border: 5px solid rgba(250, 204, 21, 0.85);
    pointer-events: none;
    opacity: 0;
  }
  .wrap.ring-active .ring {
    animation: shockwave 0.45s ease-out forwards;
  }

  .box {
    position: relative;
    width: 176px;
    height: 136px;
    background: linear-gradient(145deg, #ec4899, #be185d);
    border-radius: 16px;
    box-shadow: 0 18px 34px rgba(190, 24, 93, 0.34);
    transform-origin: bottom center;
    cursor: pointer;
    -webkit-tap-highlight-color: transparent;
  }

  .box::before {
    content: "";
    position: absolute;
    left: 50%;
    top: 0;
    transform: translateX(-50%);
    width: 28px;
    height: 100%;
    background: linear-gradient(180deg, #fde047, #f59e0b);
    pointer-events: none;
  }

  .ribbon-h {
    position: absolute;
    top: 45%;
    left: 0;
    width: 100%;
    height: 22px;
    background: linear-gradient(90deg, #f59e0b, #fde047, #f59e0b);
    transition: transform 0.25s ease, opacity 0.25s ease;
    pointer-events: none;
  }

  .box.hit-1 {
    animation: bodyHit1 0.48s cubic-bezier(0.22, 1, 0.36, 1) forwards;
    background: linear-gradient(145deg, #f43f5e, #be185d);
  }
  .box.hit-1 .ribbon-h {
    transform: scaleY(1.35);
  }

  .box.hit-2 {
    animation: bodyHit2 0.52s cubic-bezier(0.22, 1, 0.36, 1) forwards;
    background: linear-gradient(145deg, #fb7185, #9d174d);
  }
  .box.hit-2 .ribbon-h {
    transform: scaleX(1.12) scaleY(0.75);
    opacity: 0.55;
  }

  .lid {
    position: absolute;
    top: -24px;
    left: -10px;
    width: 196px;
    height: 38px;
    background: linear-gradient(145deg, #f472b6, #db2777);
    border-radius: 13px;
    box-shadow: 0 8px 16px rgba(190, 24, 93, 0.25);
    transform-origin: left bottom;
    cursor: pointer;
  }
  .lid::before {
    content: "";
    position: absolute;
    left: 50%;
    top: 0;
    transform: translateX(-50%);
    width: 30px;
    height: 100%;
    background: linear-gradient(180deg, #fef08a, #f59e0b);
    pointer-events: none;
  }
  .lid.hit-1 {
    animation: lidLift1 0.48s ease-out forwards;
  }
  .lid.hit-2 {
    animation: lidLift2 0.52s ease-out forwards;
  }

  .bow-btn {
    position: absolute;
    top: -68px;
    left: 50%;
    transform: translateX(-50%);
    width: 82px;
    height: 82px;
    border: 0;
    border-radius: 999px;
    background: transparent;
    cursor: pointer;
    font-size: 56px;
    line-height: 1;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: transform 0.2s ease;
    filter: drop-shadow(0 8px 14px rgba(0, 0, 0, 0.22));
    -webkit-tap-highlight-color: transparent;
    z-index: 2;
  }
  .bow-btn:hover {
    transform: translateX(-50%) scale(1.14) rotate(-6deg);
  }
  .box.hit-1 .bow-btn {
    transform: translateX(-50%) translateY(-10px) rotate(18deg) scale(1.15);
  }
  .box.hit-2 .bow-btn {
    transform: translate(34px, -36px) rotate(44deg) scale(1.05);
  }
</style>
</head>
<body>
  <div class="wrap" id="wrap">
    <div class="ring" id="ring"></div>
    <div class="box" id="box" role="button" tabindex="0" aria-label="Dárek">
      <div class="ribbon-h"></div>
      <div class="lid" id="lid" role="button" tabindex="0" aria-label="Víko"></div>
      <button class="bow-btn" id="bowBtn" type="button" aria-label="Mašle">🎀</button>
    </div>
  </div>
  <script>
    let clicks = 0;

    function sendToStreamlit(type, data) {
      window.parent.postMessage(
        Object.assign({ isStreamlitMessage: true, type: type }, data),
        "*"
      );
    }
    function setFrameHeight(height) {
      sendToStreamlit("streamlit:setFrameHeight", { height: height });
    }
    function setComponentValue(value) {
      sendToStreamlit("streamlit:setComponentValue", { value: value });
    }

    window.addEventListener("message", function (event) {
      const data = event.data;
      if (data && data.type === "streamlit:render") {
        setFrameHeight(295);
      }
    });

    function triggerGiftClick(event) {
      if (event) event.stopPropagation();
      clicks += 1;
      const wrap = document.getElementById("wrap");
      const box = document.getElementById("box");
      const lid = document.getElementById("lid");
      const ring = document.getElementById("ring");

      wrap.classList.add("no-idle");
      wrap.classList.remove("ring-active");
      box.classList.remove("hit-1", "hit-2");
      lid.classList.remove("hit-1", "hit-2");
      void box.offsetWidth;

      if (clicks === 1) {
        box.classList.add("hit-1");
        lid.classList.add("hit-1");
      } else {
        box.classList.add("hit-2");
        lid.classList.add("hit-2");
      }

      ring.style.animation = "none";
      void ring.offsetWidth;
      ring.style.animation = "";
      wrap.classList.add("ring-active");

      setComponentValue(clicks);
    }

    document.getElementById("box").addEventListener("click", triggerGiftClick);
    document.getElementById("lid").addEventListener("click", triggerGiftClick);
    document.getElementById("bowBtn").addEventListener("click", triggerGiftClick);

    setFrameHeight(295);
    sendToStreamlit("streamlit:componentReady", { apiVersion: 1 });
  </script>
</body>
</html>
""",
            encoding="utf-8",
        )
        st._gift_component_all_parts_v3 = components.declare_component(
            "gift_all_parts_v3", path=str(comp_dir)
        )
    return st._gift_component_all_parts_v3


def show_voucher_image(path: Path) -> None:
    sig = inspect.signature(st.image).parameters
    if "use_container_width" in sig:
        st.image(str(path), use_container_width=True)
    elif "use_column_width" in sig:
        st.image(str(path), use_column_width=True)
    else:
        st.image(str(path))


def show_video_safe(path: Path) -> None:
    video_bytes = path.read_bytes()
    sig = inspect.signature(st.video).parameters
    kwargs = {"format": "video/mp4"}
    if "autoplay" in sig:
        kwargs["autoplay"] = True
    if "loop" in sig:
        kwargs["loop"] = True
    st.video(video_bytes, **kwargs)


def image_to_pdf_bytes(img_path: Path) -> bytes:
    with Image.open(img_path) as img:
        rgb = img.convert("RGB")
        buf = io.BytesIO()
        rgb.save(buf, format="PDF", resolution=150.0)
        return buf.getvalue()


# ==========================================
# STAVOVÝ AUTOMAT
# ==========================================
if "stage" not in st.session_state:
    st.session_state.stage = "wrapped"
if "reset_nonce" not in st.session_state:
    st.session_state.reset_nonce = 0

st.markdown(
    """
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Pacifico&display=swap" rel="stylesheet" />
    <style>
    .stApp {
        background: radial-gradient(circle at top, #fff0f6 0%, #f3e8ff 60%, #ede9fe 100%);
    }
    .fancy-title {
        font-family: "Pacifico", "Georgia", cursive;
        text-align: center;
        color: #831843;
        font-size: 2.2rem;
        margin: 8px 0 6px 0;
        text-shadow: 0 2px 10px rgba(131, 24, 67, 0.12);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# KROK 1: 3 kliknutí na mašli, víko nebo tělo dárku
if st.session_state.stage == "wrapped":
    st.markdown('<div class="fancy-title">rozbal mne</div>', unsafe_allow_html=True)
    gift_component = get_gift_component()
    gift_clicks = gift_component(
        key=f"gift_all_parts_{st.session_state.reset_nonce}",
        default=0,
    )
    if gift_clicks >= 3:
        st.session_state.stage = "opening"
        st.rerun()

# KROK 2: Rozletění celého dárku
elif st.session_state.stage == "opening":
    st.markdown('<div class="fancy-title">rozbal mne</div>', unsafe_allow_html=True)
    components.html(
        """
        <style>
            html, body {
                margin: 0;
                padding: 0;
                background: transparent;
                display: flex;
                align-items: center;
                justify-content: center;
                height: 100%;
                overflow: hidden;
            }
            @keyframes lidOff {
                0% { transform: translate(6px, -22px) rotate(8deg); opacity: 1; }
                100% { transform: translate(-56px, -135px) rotate(-48deg); opacity: 0; }
            }
            @keyframes bowOff {
                0% { transform: translate(34px, -36px) rotate(44deg); opacity: 1; }
                100% { transform: translate(105px, -145px) rotate(88deg); opacity: 0; }
            }
            @keyframes boxBurst {
                0% { transform: translateY(-12px) scale(1.06, 1.05) rotate(3deg); opacity: 1; }
                35% { transform: translateY(-20px) scale(1.22, 0.86) rotate(-4deg); opacity: 1; }
                100% { transform: translateY(35px) scale(0.55, 1.25) rotate(8deg); opacity: 0; }
            }
            .box {
                position: relative;
                width: 176px;
                height: 136px;
                background: linear-gradient(145deg, #ec4899, #be185d);
                border-radius: 16px;
                margin-top: 76px;
                animation: boxBurst 0.72s ease-out forwards;
            }
            .box::before {
                content: "";
                position: absolute;
                left: 50%;
                top: 0;
                transform: translateX(-50%);
                width: 28px;
                height: 100%;
                background: linear-gradient(180deg, #fde047, #f59e0b);
            }
            .ribbon-h {
                position: absolute;
                top: 45%;
                left: 0;
                width: 100%;
                height: 22px;
                background: linear-gradient(90deg, #f59e0b, #fde047, #f59e0b);
            }
            .lid {
                position: absolute;
                top: -24px;
                left: -10px;
                width: 196px;
                height: 38px;
                background: linear-gradient(145deg, #f472b6, #db2777);
                border-radius: 13px;
                animation: lidOff 0.7s ease-out forwards;
            }
            .bow {
                position: absolute;
                top: -68px;
                left: 50%;
                margin-left: -28px;
                font-size: 56px;
                animation: bowOff 0.7s ease-out forwards;
            }
        </style>
        <div class="box">
            <div class="ribbon-h"></div>
            <div class="lid"></div>
            <div class="bow">🎀</div>
        </div>
        """,
        height=295,
    )
    time.sleep(0.72)
    st.session_state.stage = "revealed"
    st.rerun()

# KROK 3: Poukaz + stažení -> video lektorky
else:
    st.balloons()

    if VOUCHER_PATH.exists():
        show_voucher_image(VOUCHER_PATH)

        col1, col2 = st.columns(2)
        with col1:
            st.download_button(
                label="PNG",
                data=VOUCHER_PATH.read_bytes(),
                file_name=DOWNLOAD_NAME,
                mime="image/png",
                type="primary",
                **DOWNLOAD_KWARGS,
            )
        with col2:
            st.download_button(
                label="PDF",
                data=image_to_pdf_bytes(VOUCHER_PATH),
                file_name="darkovy_poukaz_tanec.pdf",
                mime="application/pdf",
                **DOWNLOAD_KWARGS,
            )
    else:
        st.error(f"Chybí `{VOUCHER_PATH.name}` vedle `app.py`.")

    st.markdown('<div class="fancy-title">lektorka</div>', unsafe_allow_html=True)
    if VIDEO_PATH.exists():
        show_video_safe(VIDEO_PATH)
    else:
        st.warning(f"Chybí `{VIDEO_PATH.name}` vedle `app.py`.")

    if st.button("↺", **BUTTON_KWARGS):
        st.session_state.stage = "wrapped"
        st.session_state.reset_nonce += 1
        st.rerun()
