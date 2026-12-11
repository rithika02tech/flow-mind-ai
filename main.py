from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from ai import workflow_agent, analyze_document
from agents import (
    orchestrator_agent,
    planner_agent,
    validator_agent
)
from executor import execute_workflow
from pdf_reader import extract_text_from_pdf

import shutil
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class PromptRequest(BaseModel):
    prompt: str


@app.get("/")
def home():
    return {
        "message": "FlowMind AI Backend Running"
    }


# ======================================
# Multi-Agent Workflow
# ======================================

@app.post("/generate")
def generate(request: PromptRequest):

    route = orchestrator_agent(request.prompt)

    if route["route"] == "workflow":

        # Agent 1 - Planner
        plan = planner_agent(request.prompt)

        # Agent 2 - Validator
        validated_plan = validator_agent(plan)

        # Agent 3 - Workflow Generator
        workflow, output = workflow_agent(validated_plan)

        # Agent 4 - Execution Agent
        execution_results = execute_workflow(workflow, output)

        return {

            "orchestrator": "Workflow Pipeline Selected",

            "goal": validated_plan["goal"],

            "tasks": validated_plan["tasks"],

            "workflow": workflow,

            "output": output,

            "execution": execution_results

        }

    return {

        "message": "Please upload a document for document analysis."

    }


# ======================================
# Document Intelligence
# ======================================

@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    upload_folder = "uploads"

    if not os.path.exists(upload_folder):
        os.makedirs(upload_folder)

    file_path = os.path.join(upload_folder, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text_from_pdf(file_path)

    analysis = analyze_document(text)

    return {

        "orchestrator": "Document Pipeline Selected",

        "filename": file.filename,

        "analysis": analysis

    }