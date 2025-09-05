from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

app = FastAPI(title="BOB SmartBot API", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "BOB SmartBot API is running!", "status": "active"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "BOB SmartBot"}

@app.post("/chat")
async def chat_endpoint(message: dict):
    return {"response": "BOB SmartBot received your message", "input": message}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=10000)
