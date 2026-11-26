from fastapi import FastAPI

app=FastAPI(
    title="EvalForge",
    description="Multi-modal LLM evaluation platform",
    version="1.0.0"
)

@app.get("/")
def home():
    return{
        "message":"Welcome to EvalForge!",
        "status":"running"
    }
@app.get("/health")
def health_check():
    return{
        "status":"healthy"
    }
    