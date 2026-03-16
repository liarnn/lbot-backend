from typing import List
from sqlalchemy.orm import Session
from app.pydantic.Model import Model, ModelDTO
from app.utils.Result import Result
from app.modeldb.ModelDB import ModelDB

def get_model(page,size,db:Session):


    query= db.query(ModelDB).order_by(ModelDB.update_time)
    total = query.count()
    offset_val = (page-1) * size
    db_models_list = query.offset(offset_val).limit(size).all()
    total = db.query(ModelDB).count()
    model_list =[Model.model_validate(model) for model in db_models_list]
    print(model_list)
    # return Result.ok_with_total(model_list,total)
    return Result.ok_with_total(model_list, total)
def add_model(model:ModelDTO,db:Session):
    # 新增模型

        model_dict = model.model_dump()
        db_model=ModelDB(**model_dict)
        db.add(db_model)
        db.commit()
        db.refresh(db_model)#会获得新增的id

def update_model(model :Model,db:Session):
    u_model = db.query(ModelDB).filter(ModelDB.id == model.id).first()
    if not u_model:
        return Result.error("模型不存在")
    model_dict = model.model_dump()
    for key, value in model_dict.items():
        setattr(u_model, key, value)
    db.commit()
    db.refresh(u_model)
    return Result.ok()



def delete_models(ids: List[ int],db:Session):
    """
       批量删除模型
       :param ids: ID 列表，例如 [1, 2, 3]
       :param db: 数据库会话
       :return: 操作结果
       """
    try:
        if not ids:
            return Result.error(message="ID 列表不能为空", code=400)
        db.query(ModelDB).filter(ModelDB.id.in_(ids)).delete(synchronize_session=False)
        db.commit()
        return Result.ok()
    except Exception as e:
        db.rollback()
        print("模型删除失败：" + e)
        return Result.error("模型删除失败:请检查模型状态")


