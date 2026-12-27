import streamlit as st
import math

st.set_page_config(
    page_title="Smart Calculator",
    page_icon="logo.svg",
    layout="wide"   # ← Ye change hai! centered se wide kiya
)

# Force mobile 4-column grid
st.markdown("""
<style>
/* Har jagah 4 columns force karo */
div[data-testid="stHorizontalBlock"] {
    display: flex !important;
    flex-direction: row !important;
    flex-wrap: nowrap !important;
    gap: 4px !important;
    width: 100% !important;
}
div[data-testid="column"] {
    flex: 1 1 0% !important;
    min-width: 0 !important;
    max-width: 25% !important;
    width: 25% !important;
}
div[data-testid="column"] button {
    padding: 6px 0 !important;
    font-size: 14px !important;
    min-height: 45px !important;
    width: 100% !important;
}
</style>
""", unsafe_allow_html=True)

col1, col2 = st.columns([1, 3])
with col1:
    st.image("logo.svg", width=90)
with col2:
    st.title("Smart Calculator")
    st.caption("Simple, fast & mobile-friendly calculator")

if "history" not in st.session_state:
    st.session_state.history = []
if "expr" not in st.session_state:
    st.session_state.expr = ""

def press(val):
    st.session_state.expr += str(val)

def clear():
    st.session_state.expr = ""

def backspace():
    st.session_state.expr = st.session_state.expr[:-1]

def evaluate():
    try:
        expr = st.session_state.expr.replace("×", "*").replace("÷", "/").replace("√", "math.sqrt")
        result = eval(expr, {"math": math, "__builtins__": {}})
        st.session_state.history.insert(0, f"{st.session_state.expr} = {result}")
        st.session_state.expr = str(result)
    except Exception:
        st.session_state.expr = "Error"

st.markdown(
    f"<div style='background:#1e1e1e;color:#00ff99;padding:20px;border-radius:12px;"
    f"font-size:28px;text-align:right;min-height:60px;word-wrap:break-word;'>"
    f"{st.session_state.expr if st.session_state.expr else '0'}</div>",
    unsafe_allow_html=True
)

st.write("")

buttons = [
    ["C", "⌫", "√", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "%", "="]
]

for row in buttons:
    cols = st.columns([1, 1, 1, 1])  # ← explicit 4 equal columns
    for col, btn in zip(cols, row):
        with col:
            if btn == "C":
                st.button(btn, on_click=clear, use_container_width=True)
            elif btn == "⌫":
                st.button(btn, on_click=backspace, use_container_width=True)
            elif btn == "=":
                st.button(btn, on_click=evaluate, use_container_width=True, type="primary")
            else:
                if btn == "√":
                    st.button(btn, on_click=press, args=("√(",), use_container_width=True)
                elif btn == "%":
                    st.button(btn, on_click=press, args=("/100",), use_container_width=True)
                else:
                    st.button(btn, on_click=press, args=(btn,), use_container_width=True)

st.divider()
col1, col2 = st.columns([3, 1])
with col1:
    st.markdown("### 🕘 History")
with col2:
    if st.button("Clear", use_container_width=True):
        st.session_state.history = []

if st.session_state.history:
    for h in st.session_state.history:
        st.code(h, language="text")
else:
    st.caption("No calculations yet.")
