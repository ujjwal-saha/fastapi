from fastapi import FastAPI,Path,HTTPException,Query,File, UploadFile,Body
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
import json
from pydantic import BaseModel,Field
from typing import Annotated, Optional
from fastapi import Form


app=FastAPI()
origins = [
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/home")
def fetchData():
    return {"message":"Welcome to the Home"}