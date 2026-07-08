from fastapi import FastAPI
from backend.api.routes.healthy import router
import uvicorn

app = FastAPI(title="ProcessMonitor",
              version="0.0.1",
              description="ProcessMonitor helps users monitor there apps or commands")

app.include_router(router)

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8756)