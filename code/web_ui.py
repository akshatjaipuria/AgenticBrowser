import asyncio
import os
from pathlib import Path
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import uvicorn
from contextlib import asynccontextmanager

from flow import Executor
from persistence import SessionStore, list_sessions

# Store running sessions state
running_sessions = {}
running_processes = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Setup
    yield
    # Teardown

app = FastAPI(lifespan=lifespan)

BASE_DIR = Path(__file__).parent
STATE_DIR = BASE_DIR / "state"

app.mount("/static", StaticFiles(directory=str(STATE_DIR)), name="static")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

async def run_agent_task(sid: str, query: str):
    store = SessionStore(sid)
    store.write_query(query)
    
    console_log_path = store.dir / "console.log"
    running_sessions[sid] = "running"
    
    import sys
    try:
        with open(console_log_path, "w") as f:
            proc = await asyncio.create_subprocess_exec(
                sys.executable, "flow.py", "--sid", sid, query,
                stdout=f,
                stderr=asyncio.subprocess.STDOUT,
                cwd=str(BASE_DIR)
            )
            running_processes[sid] = proc
            await proc.wait()
            
            if sid in running_processes:
                del running_processes[sid]
            
        if proc.returncode == 0:
            running_sessions[sid] = "completed"
        else:
            running_sessions[sid] = f"failed: exit {proc.returncode}"
    except Exception as e:
        running_sessions[sid] = f"failed: {str(e)}"

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(request=request, name="index.html", context={"request": request})

@app.post("/api/run")
async def run_query(query: str = Form(...)):
    import uuid
    sid = f"s8-{uuid.uuid4().hex[:8]}"
    asyncio.create_task(run_agent_task(sid, query))
    return {"session_id": sid}

@app.post("/api/stop/{sid}")
async def stop_run(sid: str):
    if sid in running_processes:
        proc = running_processes[sid]
        try:
            proc.terminate()
        except:
            pass
        running_sessions[sid] = "failed: aborted by user"
        del running_processes[sid]
        return {"status": "ok", "message": "Stopped"}
    return {"status": "error", "message": "Not running"}

@app.get("/api/sessions")
async def get_sessions():
    sids = list_sessions()
    sessions_data = []
    for sid in sids:
        store = SessionStore(sid)
        query = store.read_query()
        status = running_sessions.get(sid, "completed")
        sessions_data.append({"session_id": sid, "query": query, "status": status})
    # Sort by session_id reversed to get latest
    sessions_data.sort(key=lambda x: x["session_id"], reverse=True)
    return {"sessions": sessions_data}

@app.get("/api/session/{sid}")
async def get_session_details(sid: str):
    store = SessionStore(sid)
    nodes = store.read_all_nodes()
    
    # Match vision images to browser nodes
    browser_dirs = []
    browser_base = store.dir / "browser"
    if browser_base.exists():
        for b_inst in browser_base.iterdir():
            if b_inst.is_dir() and b_inst.name.startswith("browser_"):
                try:
                    ts = int(b_inst.name.split("_")[1])
                    browser_dirs.append((ts, b_inst))
                except:
                    pass

    nodes_data = []
    for node in nodes:
        res = node.result
        res_dict = res.model_dump() if res else None
        
        node_data = {
            "node_id": node.node_id,
            "skill": node.skill,
            "status": node.status,
            "inputs": node.inputs,
            "result": res_dict,
            "started_at": node.started_at,
            "completed_at": node.completed_at
        }

        # If it's a browser node, find closest vision directory within 5 seconds
        if node.skill == "browser" and node.started_at:
            closest_dir = None
            min_diff = 60.0
            for ts, b_inst in browser_dirs:
                diff = abs(ts - node.started_at)
                if diff < min_diff:
                    min_diff = diff
                    closest_dir = b_inst
            
            path = node.result.output.get("path") if (node.result and node.result.output) else None
            
            vision_data = {}
            if closest_dir and path:
                target_dir = closest_dir / path
                if not target_dir.exists():
                    target_dir = closest_dir # fallback if no subdirectory exists
                
                for img_path in target_dir.rglob("*.png"):
                    # e.g. turn_01_raw.png, turn_01_marked.png
                    name_parts = img_path.stem.split("_")
                    if len(name_parts) >= 3 and name_parts[0] == "turn":
                        try:
                            turn_idx = int(name_parts[1])
                            img_type = name_parts[2] # raw or marked
                            if turn_idx not in vision_data:
                                vision_data[turn_idx] = {}
                            rel_path = img_path.relative_to(STATE_DIR)
                            vision_data[turn_idx][img_type] = f"/static/{rel_path}"
                        except:
                            pass
                for txt_path in target_dir.rglob("*_legend.txt"):
                    name_parts = txt_path.stem.split("_")
                    if len(name_parts) >= 3 and name_parts[0] == "turn":
                        try:
                            turn_idx = int(name_parts[1])
                            if turn_idx not in vision_data:
                                vision_data[turn_idx] = {}
                            with open(txt_path, "r", encoding="utf-8") as f:
                                vision_data[turn_idx]["legend"] = f.read()
                        except:
                            pass
            node_data["vision_turns"] = vision_data
            
        nodes_data.append(node_data)
    
    # Extract final answer
    final_answer = None
    if running_sessions.get(sid, "completed") != "running":
        for node in nodes_data:
            if node["skill"] == "formatter" and node.get("result") and node["result"].get("success"):
                final_answer = node["result"].get("output", {}).get("final_answer")
                break
    
    # Read terminal logs
    console_log = ""
    console_log_path = store.dir / "console.log"
    if console_log_path.exists():
        console_log = console_log_path.read_text(errors="replace")
    
    return {
        "session_id": sid,
        "query": store.read_query(),
        "status": running_sessions.get(sid, "completed"),
        "nodes": nodes_data,
        "final_answer": final_answer,
        "console_log": console_log
    }

@app.get("/api/export/{sid}")
async def export_session(sid: str):
    import io
    import zipfile
    data = await get_session_details(sid)
    
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, "a", zipfile.ZIP_DEFLATED, False) as zip_file:
        md = f"# Execution Report: {data.get('query', 'Unknown')}\n\n"
        
        # Execution Path
        md += "## 1. Execution Path\n"
        if data["nodes"]:
            dag = " -> ".join([n["skill"] for n in data["nodes"]])
            md += f"`{dag}`\n\n"
        else:
            md += "Not available\n\n"
            
        # Browser
        md += "## 2. Browser Execution\n"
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
        
        # Extracted Data
        md += "## 3. Extracted Data\n"
        distiller_nodes = [n for n in data["nodes"] if n["skill"] == "distiller"]
        md += f"Successfully ran {len(distiller_nodes)} extraction nodes.\n\n"
        for i, d in enumerate(distiller_nodes):
            if d.get("result", {}).get("output", {}).get("markdown"):
                md += f"### Extraction {i+1}\n{d['result']['output']['markdown']}\n\n"
        
        # Visual Telemetry (Images)
        md += "## 4. Visual Telemetry\n"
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
                        img_filename = f"images/node_{safe_id}_turn{turn}.png"
                        zip_file.writestr(img_filename, sys_path.read_bytes())
                        md += f"<details>\n<summary>📷 View Frame: Node {node_id.upper()} Turn {turn}</summary>\n\n"
                        md += f"![Node {node_id.upper()} Turn {turn}]({img_filename})\n\n"
                        md += f"</details>\n\n"
        if not has_images:
            md += "No visual telemetry captured.\n\n"
            
        # Final Synthesis
        md += "## 5. Final Synthesis\n"
        if data.get("final_answer"):
            md += f"{data['final_answer']}\n\n"
        else:
            md += "No final output.\n\n"
            
        zip_file.writestr("REPORT.md", md.encode("utf-8"))
        
    zip_buffer.seek(0)
    return StreamingResponse(zip_buffer, media_type="application/zip", headers={
        "Content-Disposition": f"attachment; filename=report_{sid}.zip"
    })


@app.delete("/api/session/{sid}")
async def delete_session(sid: str):
    import shutil
    store = SessionStore(sid)
    if store.dir.exists():
        shutil.rmtree(store.dir)
    if sid in running_sessions:
        del running_sessions[sid]
    return {"status": "deleted"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8888)
