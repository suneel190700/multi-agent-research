"""
FastAPI server for Multi-Agent Research System
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import uvicorn
from main import MultiAgentResearchPipeline

app = FastAPI(title="Multi-Agent Research API", version="1.0.0")
