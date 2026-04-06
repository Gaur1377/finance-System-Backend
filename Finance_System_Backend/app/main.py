from fastapi import FastAPI
from app.database import Base, engine
from app.api.routes import user, record

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Finance Backend System")

app.include_router(user.router)
app.include_router(record.router)