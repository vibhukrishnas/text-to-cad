from fastapi import FastAPI, HTTPException
from backend.services.llm_service import LLMService
from backend.services.cad_service import CADService
from backend.schemas import DesignResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = FastAPI(title="Text-to-CAD API", description="Convert natural language to engineering designs")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

llm_service = LLMService()
cad_service = CADService()

@app.post("/generate", response_model=DesignResponse)
async def generate_design(prompt: str):
    print(f"\n{'='*60}")
    print(f"📥 Received request with prompt: {prompt}")
    print(f"{'='*60}")
    try:
        design = await llm_service.process_prompt(prompt)
        print(f"✅ Successfully generated design")
        return design
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Failed to generate design: {str(e)}")

@app.get("/download/dxf")
async def download_dxf(prompt: str): 
    # In a real app, we'd persist the design or passthe JSON back
    # For simplicity, let's just re-mock or use a temp design
    design = await llm_service.process_prompt(prompt) 
    file_path = cad_service.generate_dxf(design)
    return FileResponse(file_path, filename="design.dxf")

@app.get("/")
def read_root():
    return {"message": "Text-to-CAD API is running"}
