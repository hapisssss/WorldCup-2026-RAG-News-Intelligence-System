from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

# Import rag pipeline
from ..rag.pipeline import rag_pipeline

# Request body model
class PromptRequest(BaseModel):
    prompt: str

# Initialize FastAPI
app = FastAPI(title="RAG Inference API")

# API Endpoint
@app.post("/generate-answer")
def generate_answer(request: PromptRequest):
    response = rag_pipeline(request.prompt)
    return {
        "input": request.prompt,
        "answer": response
    }

# Run API server
if __name__ == "__main__":
    print("🚀 Starting API server at http://127.0.0.1:8000")
    uvicorn.run("src.api.main:app", host="127.0.0.1", port=8000, reload=True)

# use "py -m src.api.main" for running this Rag from the root folder
