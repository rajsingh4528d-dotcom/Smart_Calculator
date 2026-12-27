import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Smart Calculator",
    page_icon="logo.svg",
    layout="centered"
)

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
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: 'Segoe UI', sans-serif;
    background: transparent;
    color: #fff;
    padding: 5px;
  }
  .display {
    background: #1e1e1e;
    color: #00ff99;
    padding: 20px;
    border-radius: 12px;
    font-size: 28px;
    text-align: right;
    min-height: 60px;
    word-wrap: break-word;
    margin-bottom: 12px;
    font-family: monospace;
  }
  .grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
  }
  .btn {
    background: #262730;
    color: #fff;
    border: 1px solid #444;
    border-radius: 10px;
    padding: 18px 0;
    font-size: 20px;
    font-weight: 600;
    text-align: center;
    cursor: pointer;
    user-select: none;
    transition: background 0.15s;
  }
  .btn:active { background: #555; }
  .btn.primary {
    background: #ff4b4b;
    border-color: #ff4b4b;
  }
  .btn.primary:active { background: #d93b3b; }
  .history {
    margin-top: 20px;
    font-size: 14px;
    color: #aaa;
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
    historyDiv.innerHTML = '<h4>🕘 History</h4>' + history.slice(0, 5).map(h => '<div>' + h + '</div>').join('');
  }
</script>
</body>
</html>
"""

components.html(calc_html, height=600, scrolling=False)
