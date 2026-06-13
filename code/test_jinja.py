import asyncio
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
import uvicorn
import httpx

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/")
async def index(request: Request):
    return templates.TemplateResponse(request=request, name="index.html", context={"request": request})

async def test():
    config = uvicorn.Config(app, port=8889, log_level="error")
    server = uvicorn.Server(config)
    task = asyncio.create_task(server.serve())
    await asyncio.sleep(1)
    async with httpx.AsyncClient() as client:
        res = await client.get("http://localhost:8889/")
        print("Response:", res.status_code)
        if res.status_code == 500:
            print(res.text)
    task.cancel()

asyncio.run(test())
