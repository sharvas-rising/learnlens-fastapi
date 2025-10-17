from fastapi import FastAPI, BackgroundTasks
import httpx, asyncio, os

app = FastAPI()
semaphore = asyncio.Semaphore(5)  # prevent too many concurrent LLM calls

async def call_llm(prompt: str):
    """Async background LLM call."""
    async with semaphore:
        async with httpx.AsyncClient(timeout=30) as client:
          
            try:
                print("✅ LLM responded:", data["choices"][0]["message"]["content"][:80])
            except Exception as e:
                print("Call failed:", e)

@app.post("/enqueue")
async def enqueue(prompt: str, background_tasks: BackgroundTasks):
    """Fire-and-forget background call."""
    background_tasks.add_task(call_llm, prompt)
    return {"status": "queued", "prompt": prompt}

@app.get("/")
async def home():
    return {"message": "FastAPI async example on Railway"}
