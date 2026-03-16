from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.pydantic.Model import Model, ModelDTO
from app.services import model_service
from app.services.model_service import get_model
from app.utils.Result import Result
from app.utils.database import SessionLocal
from app.utils.deps import get_db

model_router = APIRouter()

@model_router.get("")
async def model(page:int=1, size:int=10,db:Session = Depends(get_db)):
    return get_model(page, size, db);
@model_router.post("")
async def model(model : ModelDTO,db:Session = Depends(get_db)):
    return model_service.add_model( model, db)
@model_router.put("")
async def model(model: Model,db:Session = Depends(get_db)):
    return model_service.update_model(model,db)
@model_router.delete("")
async def model(ids : List[int],db:Session = Depends(get_db)):
    return model_service.delete_models(ids, db)
