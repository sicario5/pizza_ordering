from pizza_database import engine
from pizza_database_model import Base, Users , Orders

Base.metadata.create_all(bind=engine)