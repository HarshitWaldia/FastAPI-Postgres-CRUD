from sqlalchemy.orm import Session
from fastapi import HTTPException

from . import models, schemas

#---READ USER FUNCTION---

def get_user(db: Session, user_id: int):
    user= db.query(models.User).filter(models.User.id == user_id).first()
    if user :
        return user
    else:
        raise HTTPException(status_code=404,details="User Not Found")

def get_user_by_email(db: Session, email: str):
    user= db.query(models.User).filter(models.User.email == email).first()
    if user :
        return user
    else:
        raise HTTPException(status_code=404,details="User Not Found")
    
def get_users(db: Session, skip: int = 0, limit: int = 100):
    user= db.query(models.User).offset(skip).limit(limit).all()
    if user :
        return user
    else:
        raise HTTPException(status_code=404,details="User Not Found")


#---CREATE FUNCTION---

def create_user(db: Session, user: schemas.Create):
    db_user = models.User(name=user.name, email=user.email)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    return db_user

#---DELETE USER FUNCTION---

def del_user(db: Session, user:models.User):
    db.delete(user)
    db.commit()

    return user


#---UPDATE USER FUNCTION---

def update_user(db:Session,user:models.User ,update:schemas.Update):
    data=update.dict(exclude_unset=True)
    for k,v in data.items():
        setattr(user,k,v)
    db.commit()
    db.refresh(user)

    return user