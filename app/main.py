from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from . import crud, models, schemas
from .database import Local_Session, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI()


# Dependency to get a DB session for each request
def get_db():
    db = Local_Session()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home():
    return {"Message": "Welcome To FastAPI Tutorial"}

@app.post("/create/", response_model=schemas.User, status_code=201)
def create_user(user: schemas.Create, db: Session = Depends(get_db)):
    # Check if a user with this email already exists
    db_user = crud.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    # Create the user
    return crud.create_user(db=db, user=user)


@app.get("/view/", response_model=List[schemas.User])
def read_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    users = crud.get_users(db, skip=skip, limit=limit)
    return users


@app.get("/user/{user_id}", response_model=schemas.User)
def read_user(user_id: int, db: Session = Depends(get_db)):
    db_user = crud.get_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="OOPS ! User Not Found")
    return db_user

@app.delete("/delete/{user_id}",response_model=schemas.User)
def delete_user(user_id:int ,db:Session=Depends(get_db)):
    db_user=crud.get_user(db,user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404,detail="OOPS ! User Not Found")
    crud.del_user(db=db,user=db_user)
    return db_user

@app.put("/update/{user_id}",response_model=schemas.User)
def update_user(user_id:int ,update:schemas.Update,db:Session=Depends(get_db)):
    db_user=crud.get_user(db,user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404,detail="OOPS ! User Not Found")
    updated_user=crud.update_user(db=db,user=db_user,update=update)
    return updated_user