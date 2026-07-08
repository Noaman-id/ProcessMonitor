from fastapi import APIRouter
import os
import json

router = APIRouter()

@router.get("/health")
def health_getter():
    return json.dumps({"pid": os.getpid()})

