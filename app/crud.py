from sqlalchemy.orm import Session
from fastapi import HTTPException

from . import models, schemas

#---READ USER FUNCTION---

def get_user(db: Session, user_id: int):
    user= db.query(models.User).filter(models.User.id == user_id).first()
    if user :
        return user
    else:
        raise HTTPException(status_code=404,detail="User Not Found")

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

    
def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.User).offset(skip).limit(limit).all()
    # if user :
    #     return user
    # else:
    #     raise HTTPException(status_code=404,detail="User Not Found")


#---CREATE FUNCTION---

def create_user(db: Session, user: schemas.Create):
    db_user = models.User(name=user.name, email=user.email)

    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    return db_user


#---DELETE USER FUNCTION---

def del_user(db: Session, user_id: int):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if user:
        db.delete(user)
        db.commit()
        return user
    raise HTTPException(status_code=404, detail="User Not Found")


#---UPDATE USER FUNCTION---

def update_user(db: Session, user: models.User, update: schemas.Update):
    data = update.model_dump(exclude_unset=True)
    if "email" in data:
        email_exists = db.query(models.User).filter(models.User.email == data["email"]).first()
        if email_exists and email_exists.id != user.id:
            raise HTTPException(status_code=400, detail="Email already registered.")
    for key, value in data.items():
        setattr(user, key, value)

    db.commit()
    db.refresh(user)
    return user
