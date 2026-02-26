from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import os
import requests

app = FastAPI()

OP_URL = os.getenv('OP_URL')
OP_KEY = os.getenv('OP_API_KEY')

class TaskTemplate(BaseModel):
    project_id: int
    subject: str
    description: str
    type_id: int = 1
    priority_id: int = 2

@app.post("/task/create")
def create_task(template: TaskTemplate):
    url = f"{OP_URL}/api/v3/projects/{template.project_id}/work_packages"
    headers = {"Authorization": f"Bearer {OP_KEY}"} if OP_KEY else {}
    
    payload = {
        "workPackage": {
            "subject": template.subject,
            "description": {"raw": template.description}
        }
    }
    
    if OP_URL and OP_KEY:
        resp = requests.post(url, headers=headers, json=payload)
        return {"created": resp.status_code == 201, "data": resp.json()}
    return {"dry_run": True, "payload": payload}

@app.post("/task/bulk")
def bulk_create(templates: List[TaskTemplate]):
    results = []
    for t in templates:
        results.append(create_task(t))
    return {"created": len(results), "results": results}