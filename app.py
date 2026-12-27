import streamlit as st
import math

st.set_page_config(
    page_title="Smart Calculator",
    page_icon="logo.svg",
    layout="centered"
)

# Mobile pe force 4-column grid
st.markdown("""
<style>
.calc-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 6px;
    margin-top: 10px;
}
.calc-btn {
    background-color: #262730;
    color: #ffffff;
    border: 1px solid #444;
    border-radius: 8px;
    padding: 14px 0;
    font-size: 18px;
    font-weight: 600;
    text-align: center;
    cursor: pointer;
    transition: background 0.2s;
    user-select: none;
}
.calc-btn:active {
    background-color: #444;
}
.calc-btn.primary {
    background-color: #ff4b4b;
    border-color: #ff4b4b;
}
.display-box {
    background-color: #1e1e1e;
    color: #00ff99;
    padding: 20px;
    border-radius: 12px;
    font-size: 28px;
    text-align: right;
    min-height: 60px;
    word-wrap: break-word;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)

# Header
col1, col2 = st.columns([1, 3])
with col1:
    st.image("logo.svg", width=90)
with col2:
    st.title("Smart Calculator")
    st.caption("Simple, fast & mobile-friendly calculator")

# Session state
if "history" not in st.session_state:
    st.session_state.history = []

if "expr" not in st.session_state:
    st.session_state.expr = ""

# Display
st.markdown(
    f"<div class='display-box'>{st.session_state.expr if st.session_state.expr else '0'}</div>",
    unsafe_allow_html=True
)

# Buttons grid (HTML + Streamlit buttons mix)
buttons = [
    ["C", "⌫", "√", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "%", "="]
]

# CSS grid wrapper start
st.markdown('<div class="calc-grid">', unsafe_allow_html=True)

for row in buttons:
    cols = st.columns(4)
    for col, btn in zip(cols, row):
        with col:
            if btn == "C":
                st.button(btn, on_click=lambda: st.session_state.update(expr=""), use_container_width=True, key=f"btn_{btn}_{id(row)}")
            elif btn == "⌫":
                st.button(btn, on_click=lambda: st.session_state.update(expr=st.session_state.expr[:-1]), use_container_width=True, key=f"btn_{btn}_{id(row)}")
            elif btn == "=":
                st.button(btn, on_click=lambda: evaluate(), use_container_width=True, type="primary", key=f"btn_{btn}_{id(row)}")
            else:
                if btn == "√":
                    st.button(btn, on_click=lambda: st.session_state.update(expr=st.session_state.expr + "√("), use_container_width=True, key=f"btn_{btn}_{id(row)}")
                elif btn == "%":
                    st.button(btn, on_click=lambda: st.session_state.update(expr=st.session_state.expr + "/100"), use_container_width=True, key=f"btn_{btn}_{id(row)}")
                else:
                    st.button(btn, on_click=lambda b=btn: st.session_state.update(expr=st.session_state.expr + b), use_container_width=True, key=f"btn_{btn}_{id(row)}")

st.markdown('</div>', unsafe_allow_html=True)

# Evaluate function
def evaluate():
    try:
        expr = st.session_state.expr.replace("×", "*").replace("÷", "/").replace("√", "math.sqrt")
        result = eval(expr, {"math": math, "__builtins__": {}})
        st.session_state.history.insert(0, f"{st.session_state.expr} = {result}")
        st.session_state.expr = str(result)
    except Exception:
        st.session_state.expr = "Error"

# History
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
