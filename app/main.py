from enum import Enum
from typing import Any
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import asyncio
import json

from pydantic import BaseModel, Field

app = FastAPI()
templates = Jinja2Templates(directory="app/templates")
app.mount("/static", StaticFiles(directory="app/static"), name="static")


class SSEEventType(str, Enum):
    """Server-Sent Events types"""

    MESSAGE = "message"
    CLOSE = "close"
    ERROR = "error"


class SSEMessage(BaseModel):
    event: SSEEventType
    data: dict[str, Any] = Field(default_factory=dict)

    def to_sse_format(self) -> str:
        data_json = json.dumps(self.data) if self.data else {}
        return f"event: {self.event.value}\ndata: {data_json}\n\n"


@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/send-message")
async def send_message(
    message: str = Form(...),
):
    return HTMLResponse(
        f"""<div id="sse-connector" hx-ext='sse' sse-connect='/sse' sse-swap='message' sse-close='close'>
    </div>"""
    )


async def event_generator(request: Request):
    fuse = True
    while fuse:
        for i in range(3):
            if await request.is_disconnected():
                break
            yield SSEMessage(
                event=SSEEventType.MESSAGE, data={"message": f"Server message {i+1}"}
            ).to_sse_format()
            await asyncio.sleep(1)

        fuse = False

    yield SSEMessage(event=SSEEventType.CLOSE).to_sse_format()


@app.get("/sse")
async def sse(request: Request):
    return StreamingResponse(
        event_generator(request),
        media_type="text/event-stream",
        headers={
            "X-Accel-Buffering": "no",
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
        },
    )
