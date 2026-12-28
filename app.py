import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Smart Calculator",
    page_icon="logo.png",
    layout="centered"
)

st.markdown('<link rel="manifest" href="manifest.json">', unsafe_allow_html=True)

st.markdown("""
<style>
footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

col1, col2 = st.columns([1, 3])
with col1:
    st.image("logo.svg", width=90)
with col2:
    st.title("Smart Calculator")
    st.caption("Simple, fast & mobile-friendly calculator")

calc_html = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: 'Segoe UI', sans-serif;
    background: transparent;
    color: #fff;
    padding: 2px;
  }
  .display {
    background: #1e1e1e;
    color: #00ff99;
    padding: 15px;
    border-radius: 10px;
    font-size: 24px;
    text-align: right;
    min-height: 55px;
    word-wrap: break-word;
    margin-bottom: 8px;
    font-family: monospace;
    border: 1px solid #333;
  }
  .grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 6px;
    width: 100%;
  }
  .btn {
    background: #262730;
    color: #fff;
    border: 1px solid #444;
    border-radius: 8px;
    padding: 12px 0;
    font-size: 18px;
    font-weight: 600;
    text-align: center;
    cursor: pointer;
    user-select: none;
    -webkit-tap-highlight-color: transparent;
  }
  .btn:active { background: #555; }
  .btn.primary {
    background: #ff4b4b;
    border-color: #ff4b4b;
  }
  .history {
    margin-top: 12px;
    font-size: 12px;
    color: #aaa;
    font-family: monospace;
  }
  .history h4 {
    color: #fff;
    margin-bottom: 4px;
    font-size: 14px;
  }
</style>
</head>
<body>
  <div class="display" id="display">0</div>
  <div class="grid" id="grid"></div>
  <div class="history" id="history"></div>

<script>
  const grid = document.getElementById('grid');
  const display = document.getElementById('display');
  const historyDiv = document.getElementById('history');
  const buttons = [
    'C','⌫','√','÷',
    '7','8','9','×',
    '4','5','6','-',
    '1','2','3','+',
    '0','.','%','='
  ];
  let expr = '';
  let history = [];

  buttons.forEach(b => {
    const btn = document.createElement('div');
    btn.className = 'btn' + (b === '=' ? ' primary' : '');
    btn.textContent = b;
    btn.onclick = () => handleClick(b);
    grid.appendChild(btn);
  });

  function handleClick(b) {
    if (b === 'C') expr = '';
    else if (b === '⌫') expr = expr.slice(0, -1);
    else if (b === '=') evaluate();
    else if (b === '√') expr += '√(';
    else if (b === '%') expr += '/100';
    else expr += b;
    updateDisplay();
  }

  function evaluate() {
    try {
      let e = expr.replace(/×/g, '*').replace(/÷/g, '/').replace(/√/g, 'Math.sqrt');
      let result = eval(e);
      history.unshift(expr + ' = ' + result);
      expr = String(result);
      updateHistory();
    } catch (err) {
      expr = 'Error';
    }
  }

  function updateDisplay() {
    display.textContent = expr || '0';
  }

  function updateHistory() {
    if (history.length === 0) {
      historyDiv.innerHTML = '';
      return;
    }
    historyDiv.innerHTML = '<h4>🕘 History</h4>' +
      history.slice(0, 5).map(h => '<div>' + h + '</div>').join('');
  }
</script>
</body>
</html>
"""

components.html(calc_html, height=600, scrolling=False)
