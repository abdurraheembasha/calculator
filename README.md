# Ex.06 Design of a Standard Calculator
## Date:05-12-26

## AIM:
To design a web application for a standard calculator with minimum five operations using JavaScript.

## DESIGN STEPS:

### Step 1:
Clone the github repository and create Django admin interface.

### Step 2:
Change settings.py file to allow request from all hosts.

### Step 3:
Use CSS for creating attractive colors.

### Step 4:
Write JavaScript program for implementing five different operations.

### Step 5:
Validate the HTML and CSS code.

### Step 6:
Publish the website in Localhost.

## PROGRAM :
```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#f5f4f0">
  <title>Calculator</title>
  <style>
    :root {
      color-scheme: light;
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      background: #f5f4f0;
      color: #20231f;
      font-synthesis: none;
    }

    * { box-sizing: border-box; }

    body {
      min-height: 100vh;
      margin: 0;
      display: grid;
      place-items: center;
      padding: 20px;
      background: #f5f4f0;
    }

    .calculator {
      width: min(100%, 380px);
      padding: 28px;
      border: 1px solid #e8e6df;
      border-radius: 28px;
      background: #fff;
      box-shadow: 0 18px 55px rgba(48, 47, 39, .09);
    }

    .heading {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin: 0 2px 18px;
    }

    .brand {
      color: #7d8077;
      font-size: 11px;
      font-weight: 700;
      letter-spacing: .16em;
    }

    h1 {
      margin: 0;
      color: #a4a69e;
      font-size: 11px;
      font-weight: 600;
      letter-spacing: .04em;
    }

    .screen {
      min-height: 132px;
      display: flex;
      flex-direction: column;
      justify-content: flex-end;
      align-items: flex-end;
      overflow: hidden;
      padding: 12px 4px 22px;
      text-align: right;
    }

    .expression {
      min-height: 22px;
      max-width: 100%;
      overflow: hidden;
      color: #a4a69e;
      font-size: 15px;
      text-overflow: ellipsis;
      white-space: nowrap;
    }

    .display {
      max-width: 100%;
      overflow: hidden;
      color: #20231f;
      font-size: clamp(42px, 12vw, 54px);
      font-variant-numeric: tabular-nums;
      font-weight: 450;
      letter-spacing: -.055em;
      text-overflow: ellipsis;
      white-space: nowrap;
    }

    .keys {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 11px;
    }

    button {
      min-height: 62px;
      border: 0;
      border-radius: 19px;
      background: #f4f3ef;
      color: #30332e;
      cursor: pointer;
      font: inherit;
      font-size: 19px;
      font-weight: 550;
      transition: background .15s ease, color .15s ease, transform .15s ease;
    }

    button:hover { background: #eae9e3; }
    button:active { transform: scale(.96); }
    button:focus-visible { outline: 2px solid #3e765e; outline-offset: 3px; }
    button.utility { background: #e8eee8; color: #3e765e; }
    button.utility:hover { background: #dce7dc; }
    button.operator { background: #f7ede2; color: #a75e2d; font-size: 22px; }
    button.operator:hover { background: #f1e2d2; }
    button.equals { background: #3e765e; color: #fff; font-size: 22px; }
    button.equals:hover { background: #32664f; }
    .hint {
      margin: 18px 0 0;
      color: #a4a69e;
      font-size: 12px;
      text-align: center;
    }

    @media (max-width: 380px) {
      .calculator { padding: 20px; }
      .keys { gap: 9px; }
      button { min-height: 56px; }
    }
  </style>
</head>
<body>
  <main class="calculator" aria-label="Calculator">
    <header class="heading">
      <div class="brand">CALCULATOR</div>
      <h1>Simple mode</h1>
    </header>

    <section class="screen" aria-live="polite" aria-atomic="true">
      <div class="expression" id="expression"></div>
      <output class="display" id="display" aria-label="Result">0</output>
    </section>

    <section class="keys" aria-label="Calculator keys">
      <button class="utility" data-action="clear" aria-label="Clear">AC</button>
      <button class="utility" data-action="sqrt" aria-label="Square root">√</button>
      <button class="utility" data-action="percent" aria-label="Percent">%</button>
      <button class="operator" data-operator="/" aria-label="Divide">÷</button>

      <button data-digit="7">7</button>
      <button data-digit="8">8</button>
      <button data-digit="9">9</button>
      <button class="operator" data-operator="*" aria-label="Multiply">×</button>

      <button data-digit="4">4</button>
      <button data-digit="5">5</button>
      <button data-digit="6">6</button>
      <button class="operator" data-operator="-" aria-label="Subtract">−</button>

      <button data-digit="1">1</button>
      <button data-digit="2">2</button>
      <button data-digit="3">3</button>
      <button class="operator" data-operator="+" aria-label="Add">+</button>

      <button class="utility" data-action="sign" aria-label="Change sign">±</button>
      <button data-digit="0">0</button>
      <button data-action="decimal" aria-label="Decimal point">.</button>
      <button class="equals" data-action="equals" aria-label="Equals">=</button>
    </section>
    <p class="hint">Use your keyboard or click the keys</p>
  </main>

  <script>
    const display = document.querySelector("#display");
    const expression = document.querySelector("#expression");
    let currentValue = "0";
    let storedValue = null;
    let pendingOperator = null;
    let replaceCurrent = false;

    const symbols = { "+": "+", "-": "−", "*": "×", "/": "÷" };

    function render() {
      display.textContent = currentValue;
    }

    function formatResult(value) {
      if (!Number.isFinite(value)) {
        throw new Error("Result is outside the supported range.");
      }
      return String(Number(value.toPrecision(12)));
    }

    function calculate(left, right, operator) {
      if (operator === "/" && right === 0) {
        throw new Error("Cannot divide by zero");
      }
      const operations = {
        "+": () => left + right,
        "-": () => left - right,
        "*": () => left * right,
        "/": () => left / right
      };
      return formatResult(operations[operator]());
    }

    function showError(message) {
      currentValue = message;
      storedValue = null;
      pendingOperator = null;
      replaceCurrent = true;
      expression.textContent = "";
      render();
    }

    function inputDigit(digit) {
      if (replaceCurrent || currentValue === "0") {
        currentValue = digit;
        replaceCurrent = false;
      } else if (currentValue.length < 14) {
        currentValue += digit;
      }
      render();
    }

    function inputDecimal() {
      if (replaceCurrent) {
        currentValue = "0";
        replaceCurrent = false;
      }
      if (!currentValue.includes(".")) {
        currentValue += ".";
      }
      render();
    }

    function chooseOperator(operator) {
      if (pendingOperator && !replaceCurrent) {
        try {
          currentValue = calculate(storedValue, Number(currentValue), pendingOperator);
        } catch (error) {
          showError(error.message);
          return;
        }
      }
      storedValue = Number(currentValue);
      pendingOperator = operator;
      replaceCurrent = true;
      expression.textContent = `${currentValue} ${symbols[operator]}`;
      render();
    }

    function evaluate() {
      if (!pendingOperator || storedValue === null || replaceCurrent) return;
      const left = storedValue;
      const right = Number(currentValue);
      const operator = pendingOperator;
      try {
        currentValue = calculate(left, right, operator);
        expression.textContent = `${left} ${symbols[operator]} ${right} =`;
        storedValue = null;
        pendingOperator = null;
        replaceCurrent = true;
        render();
      } catch (error) {
        showError(error.message);
      }
    }

    function performAction(action) {
      if (action === "clear") {
        currentValue = "0";
        storedValue = null;
        pendingOperator = null;
        replaceCurrent = false;
        expression.textContent = "";
      } else if (action === "backspace") {
        if (replaceCurrent || currentValue.startsWith("Cannot")) return;
        currentValue = currentValue.length > 1 ? currentValue.slice(0, -1) : "0";
        if (currentValue === "-") currentValue = "0";
      } else if (action === "sign") {
        if (currentValue !== "0" && !currentValue.startsWith("Cannot")) {
          currentValue = String(-Number(currentValue));
        }
      } else if (action === "percent") {
        if (!currentValue.startsWith("Cannot")) {
          currentValue = formatResult(Number(currentValue) / 100);
        }
      } else if (action === "sqrt") {
        if (Number(currentValue) < 0) {
          showError("Invalid input");
          return;
        }
        expression.textContent = `√(${currentValue})`;
        currentValue = formatResult(Math.sqrt(Number(currentValue)));
        replaceCurrent = true;
      } else if (action === "decimal") {
        inputDecimal();
        return;
      } else if (action === "equals") {
        evaluate();
        return;
      }
      render();
    }

    document.querySelector(".keys").addEventListener("click", (event) => {
      const button = event.target.closest("button");
      if (!button) return;
      if (button.dataset.digit !== undefined) inputDigit(button.dataset.digit);
      else if (button.dataset.operator) chooseOperator(button.dataset.operator);
      else if (button.dataset.action) performAction(button.dataset.action);
    });

    document.addEventListener("keydown", (event) => {
      if (/^\d$/.test(event.key)) inputDigit(event.key);
      else if (event.key === ".") inputDecimal();
      else if (["+", "-", "*", "/"].includes(event.key)) chooseOperator(event.key);
      else if (event.key === "Enter" || event.key === "=") evaluate();
      else if (event.key === "Backspace") performAction("backspace");
      else if (event.key === "Escape") performAction("clear");
      else return;
      event.preventDefault();
    });

    render();
  </script>
</body>
</html>
```
## OUTPUT:
![alt text](image-1.png)
## RESULT:
The program for designing a standard calculator using HTML, CSS and JavaScript is executed successfully.
