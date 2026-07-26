from fastapi import FastAPI
from src.api.routes import router
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="AI Co-Worker Engine")

app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
