# 🌐 AgenticBrowser: Autonomous AI Web Automator

![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)
![Playwright](https://imgshields.io/badge/Playwright-Enabled-brightgreen)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-teal)

AgenticBrowser is a highly autonomous, multi-modal AI agent built to execute complex, multi-step web automation and data extraction tasks. It features a stunning **Visual Telemetry Dashboard**, an intelligent **Execution Orchestrator**, and a state-of-the-art **4-Layer Escalation Cascade** to bypass anti-bot mechanisms.

### 🎥 Watch the Demo
[![AgenticBrowser Demo](https://img.youtube.com/vi/7Fi9Lz3KrSA/maxresdefault.jpg)](https://youtu.be/7Fi9Lz3KrSA "Watch the AgenticBrowser Demo")

---

## ✨ Key Features

### 1. 🧠 Dynamic Planner DAG & Orchestrator
AgenticBrowser doesn't just execute static scripts. The Orchestrator operates on a reactive, acyclic graph (DAG) framework:
- **Planner**: Generates a live execution plan based on the goal.
- **Browser**: Actively navigates, clicks, scrolls, and types.
- **Distiller**: Extracts exactly the requested data from messy HTML/Vision contexts.
- **Critic**: Validates the output. If it fails, the Critic forces the Planner to re-route the execution path to fix the problem autonomously!

### 2. 🛡️ 4-Layer Execution Cascade
To maximize speed and minimize cost, the agent evaluates the cheapest possible way to browse before escalating:
1. **HTTP Extract**: Sub-second scraping via pure `httpx` and stealth headers.
2. **Deterministic Selectors**: Instant DOM manipulation if structural anchors are known.
3. **Accessibility (A11y) Tree**: Boots a stealth Playwright instance and maps the DOM to an interactive A11y tree, allowing the LLM to navigate via numeric tags (e.g., `click [mark 14]`).
4. **Vision Set-of-Marks (SOM)**: As a last resort, falls back to a multi-modal Vision LLM, drawing literal bounding boxes on the screen to click elements visually.

### 3. 📊 Visual Telemetry Dashboard
AgenticBrowser ships with a stunning, real-time UI dashboard running on port `8888`:
- Watch the **Neural Execution Path** build live.
- View **Visual Telemetry** frames to see exactly what the agent is clicking.
- One-click **Download Report (.zip)** export feature for perfectly formatted markdown sharing.

---

## 🚀 Examples in Action

### Comprehensive Report: Compare 3 laptops under ₹80,000 on flipkart (s8-9b6f3eb7)

#### 1. Execution Path
`planner -> browser -> distiller -> formatter -> critic`

#### 2. Browser Execution
- **Paths Chosen:** a11y
- **Actions Taken:**
  - Node N:2 Turn 1: click
  - Node N:2 Turn 2: scroll
  - Node N:2 Turn 3: click
  - Node N:2 Turn 4: done

#### 3. Extracted Data
Successfully ran 1 extraction nodes.

#### 4. Visual Telemetry
<details>
<summary>📷 View Frame: Node N:2 Turn 4</summary>

![Node N:2 Turn 4](images/s8-9b6f3eb7_node_n_2_turn4.png)

</details>

<details>
<summary>📷 View Frame: Node N:2 Turn 1</summary>

![Node N:2 Turn 1](images/s8-9b6f3eb7_node_n_2_turn1.png)

</details>

<details>
<summary>📷 View Frame: Node N:2 Turn 2</summary>

![Node N:2 Turn 2](images/s8-9b6f3eb7_node_n_2_turn2.png)

</details>

<details>
<summary>📷 View Frame: Node N:2 Turn 3</summary>

![Node N:2 Turn 3](images/s8-9b6f3eb7_node_n_2_turn3.png)

</details>

#### 5. Final Synthesis
Here is a comparison of three laptops currently available on Flipkart for under ₹80,000:

| Model Name | Price | Key Specifications |
| :--- | :--- | :--- |
| HP Intel Core i5 12th Gen | ₹46,990 | Intel Core i5 (12th Gen), 16 GB RAM, Windows 11 |
| HP 15 (AMD Ryzen 3) | ₹43,990 | AMD Ryzen 3 Quad Core, 8 GB RAM, Windows 11 |
| Lenovo 100e Chromebook | ₹17,490 | MediaTek Kompanio 528, 4 GB RAM, Chrome OS |

---

### Comprehensive Report: Compare top 3 Hugging Face text-generation models sorted by likes. (s8-96feabd2)

#### 1. Execution Path
`planner -> browser -> distiller -> critic -> planner -> browser -> distiller -> critic -> planner -> browser -> distiller -> critic -> planner -> browser -> distiller -> formatter -> critic`

#### 2. Browser Execution
- **Paths Chosen:** a11y
- **Actions Taken:**
  - Node N:2 Turn 1: click
  - Node N:2 Turn 2: click
  - Node N:2 Turn 3: click
  - Node N:2 Turn 4: done
  - Node N:7 Turn 1: click
  - Node N:7 Turn 2: click
  - Node N:7 Turn 3: click
  - Node N:7 Turn 4: done
  - Node N:12 Turn 1: click
  - Node N:12 Turn 2: click
  - Node N:12 Turn 3: click
  - Node N:12 Turn 4: done
  - Node N:17 Turn 1: click
  - Node N:17 Turn 2: click
  - Node N:17 Turn 3: click
  - Node N:17 Turn 4: click
  - Node N:17 Turn 5: done

#### 3. Extracted Data
Successfully ran 4 extraction nodes.

#### 4. Visual Telemetry
<details>
<summary>📷 View Frame: Node N:2 Turn 4</summary>

![Node N:2 Turn 4](images/s8-96feabd2_node_n_2_turn4.png)

</details>

<details>
<summary>📷 View Frame: Node N:2 Turn 1</summary>

![Node N:2 Turn 1](images/s8-96feabd2_node_n_2_turn1.png)

</details>

<details>
<summary>📷 View Frame: Node N:2 Turn 2</summary>

![Node N:2 Turn 2](images/s8-96feabd2_node_n_2_turn2.png)

</details>

<details>
<summary>📷 View Frame: Node N:2 Turn 3</summary>

![Node N:2 Turn 3](images/s8-96feabd2_node_n_2_turn3.png)

</details>

<details>
<summary>📷 View Frame: Node N:7 Turn 4</summary>

![Node N:7 Turn 4](images/s8-96feabd2_node_n_7_turn4.png)

</details>

<details>
<summary>📷 View Frame: Node N:7 Turn 1</summary>

![Node N:7 Turn 1](images/s8-96feabd2_node_n_7_turn1.png)

</details>

<details>
<summary>📷 View Frame: Node N:7 Turn 2</summary>

![Node N:7 Turn 2](images/s8-96feabd2_node_n_7_turn2.png)

</details>

<details>
<summary>📷 View Frame: Node N:7 Turn 3</summary>

![Node N:7 Turn 3](images/s8-96feabd2_node_n_7_turn3.png)

</details>

<details>
<summary>📷 View Frame: Node N:12 Turn 4</summary>

![Node N:12 Turn 4](images/s8-96feabd2_node_n_12_turn4.png)

</details>

<details>
<summary>📷 View Frame: Node N:12 Turn 1</summary>

![Node N:12 Turn 1](images/s8-96feabd2_node_n_12_turn1.png)

</details>

<details>
<summary>📷 View Frame: Node N:12 Turn 2</summary>

![Node N:12 Turn 2](images/s8-96feabd2_node_n_12_turn2.png)

</details>

<details>
<summary>📷 View Frame: Node N:12 Turn 3</summary>

![Node N:12 Turn 3](images/s8-96feabd2_node_n_12_turn3.png)

</details>

<details>
<summary>📷 View Frame: Node N:17 Turn 5</summary>

![Node N:17 Turn 5](images/s8-96feabd2_node_n_17_turn5.png)

</details>

<details>
<summary>📷 View Frame: Node N:17 Turn 4</summary>

![Node N:17 Turn 4](images/s8-96feabd2_node_n_17_turn4.png)

</details>

<details>
<summary>📷 View Frame: Node N:17 Turn 1</summary>

![Node N:17 Turn 1](images/s8-96feabd2_node_n_17_turn1.png)

</details>

<details>
<summary>📷 View Frame: Node N:17 Turn 2</summary>

![Node N:17 Turn 2](images/s8-96feabd2_node_n_17_turn2.png)

</details>

<details>
<summary>📷 View Frame: Node N:17 Turn 3</summary>

![Node N:17 Turn 3](images/s8-96feabd2_node_n_17_turn3.png)

</details>

#### 5. Final Synthesis
Based on current Hugging Face data, here are the top 3 text-generation models ranked by the number of likes:

1. **deepseek-ai/DeepSeek-R1**: 13.4k likes (5.59M downloads)
2. **meta-llama/Meta-Llama-3-8B**: 6.57k likes (1.19M downloads)
3. **meta-llama/Llama-3.1-8B-Instruct**: 6.06k likes (9.87M downloads)



## ⚙️ Project Structure

- `code/`: The core agent engine.
  - `web_ui.py`: The FastAPI dashboard backend & Telemetry socket.
  - `flow.py`: The Execution Orchestrator and state machine.
  - `skills/browser.py`: The Layered Cascade logic and stealth Playwright driver.
- `llm_gatewayV9/`: Custom reverse proxy that load balances and handles rate limit (`429`/`503`) quotas perfectly.

---

## 🛠️ Setup Instructions

This project uses two separate virtual environments to keep dependencies clean.

### 1. Start the Gateway
```bash
cd llm_gatewayV9
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Runs the gateway proxy on port 8109
uv run main.py
```

### 2. Start the Agent Dashboard
```bash
cd code
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium

# Start the beautiful dashboard UI on port 8888
python web_ui.py
```

Access the UI at `http://localhost:8888` and submit your first directive!
