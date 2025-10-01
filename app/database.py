from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import URL

# url_object = URL.create(
#     drivername="postgresql+psycopg2",
#     username="postgres",
#     password="Harshit", 
#     host="localhost",
#     port=5432
#     database="mydb",
# )
# engine=create_engine(url_object)

engine= create_engine("postgresql+psycopg2://postgres:Harshit@localhost:5432/mydb")
Local_Session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base=declarative_base()
