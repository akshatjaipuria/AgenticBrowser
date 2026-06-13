import asyncio
import os
import shutil
from pathlib import Path

import sys
sys.path.append(os.getcwd())
from web_ui import get_session_details, STATE_DIR

ROOT_DIR = Path(__file__).parent.parent
IMAGES_DIR = ROOT_DIR / "images"
IMAGES_DIR.mkdir(exist_ok=True)

async def generate_report(sid: str):
    data = await get_session_details(sid)
    
    md = f"### Comprehensive Report: {data.get('query', 'Unknown')} ({sid})\n\n"
    
    md += "#### 1. Execution Path\n"
    if data["nodes"]:
        dag = " -> ".join([n["skill"] for n in data["nodes"]])
        md += f"`{dag}`\n\n"
    else:
        md += "Not available\n\n"
        
    md += "#### 2. Browser Execution\n"
    browser_nodes = [n for n in data["nodes"] if n["skill"] == "browser"]
    paths = list(set([n.get("result", {}).get("output", {}).get("path") for n in browser_nodes if n.get("result", {}).get("output", {}).get("path")]))
    md += f"- **Paths Chosen:** {', '.join(paths) if paths else 'Unknown'}\n"
    md += "- **Actions Taken:**\n"
    for b in browser_nodes:
        node_id = b.get("node_id", "Unknown")
        actions = b.get("result", {}).get("output", {}).get("actions", [])
        for a in actions:
            acts = ", ".join([act["type"] for act in a.get("actions", [])]) if a.get("actions") else "Analyzed"
            md += f"  - Node {node_id.upper()} Turn {a.get('turn')}: {acts}\n"
    md += "\n"
    
    md += "#### 3. Extracted Data\n"
    distiller_nodes = [n for n in data["nodes"] if n["skill"] == "distiller"]
    md += f"Successfully ran {len(distiller_nodes)} extraction nodes.\n\n"
    for i, d in enumerate(distiller_nodes):
        if d.get("result", {}).get("output", {}).get("markdown"):
            md += f"##### Extraction {i+1}\n{d['result']['output']['markdown']}\n\n"
    
    md += "#### 4. Visual Telemetry\n"
    has_images = False
    for b in browser_nodes:
        node_id = b.get("node_id", "Unknown")
        vision = b.get("vision_turns", {})
        for turn, imgs in vision.items():
            img_url = imgs.get("marked") or imgs.get("raw")
            if img_url:
                has_images = True
                rel_path = img_url.replace("/static/", "")
                sys_path = STATE_DIR / rel_path
                if sys_path.exists():
                    safe_id = node_id.replace(":", "_")
                    img_filename = f"{sid}_node_{safe_id}_turn{turn}.png"
                    
                    shutil.copy(sys_path, IMAGES_DIR / img_filename)
                    
                    md += f"<details>\n<summary>📷 View Frame: Node {node_id.upper()} Turn {turn}</summary>\n\n"
                    md += f"![Node {node_id.upper()} Turn {turn}](images/{img_filename})\n\n"
                    md += f"</details>\n\n"
    if not has_images:
        md += "No visual telemetry captured.\n\n"
        
    md += "#### 5. Final Synthesis\n"
    if data.get("final_answer"):
        md += f"{data['final_answer']}\n\n"
    else:
        md += "No final output.\n\n"
        
    return md

async def main():
    report1 = await generate_report("s8-9b6f3eb7")
    report2 = await generate_report("s8-96feabd2")
    
    readme_path = ROOT_DIR / "README.md"
    content = readme_path.read_text()
    
    start_idx = content.find("## 🚀 Examples in Action")
    end_idx = content.find("## ⚙️ Project Structure")
    
    if start_idx != -1 and end_idx != -1:
        new_examples = "## 🚀 Examples in Action\n\n" + report1 + "---\n\n" + report2 + "\n\n"
        new_content = content[:start_idx] + new_examples + content[end_idx:]
        readme_path.write_text(new_content)
        print("Successfully updated README.md")

if __name__ == "__main__":
    asyncio.run(main())
