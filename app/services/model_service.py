
from app.dao.model_dao import add_model as dao_add_model,get_model as dao_get_model
from app.dao.model_dao import delete_models as dao_delete_models,update_model as dao_update_model
from app.pydantic.Model import ModelDTO, Model
from app.utils.Result import Result
from sqlalchemy.orm import Session

def get_model(page, size, db:Session):

    return dao_get_model(page, size, db)
def add_model(model,db:Session):
    try :
        dao_add_model(model, db)
        return Result.ok()
    except Exception as e:
        db.rollback()
        print(f"模型添加失败：{str(e)}")
        return Result.error("添加失败")


def update_model(model:Model,db:Session):
    try :
        dao_update_model(model, db)
        return Result.ok()
    except Exception as e:
        db.rollback()
        print( f"模型更新失败：{str(e)}" )
        return Result.error("更新失败")

def delete_models(ids,db:Session):
    try:
        dao_delete_models(ids, db)
        return Result.ok()
    except Exception as e:
        db.rollback()
        print(f"模型删除失败：{str(e)}")
    return Result.error("删除失败")