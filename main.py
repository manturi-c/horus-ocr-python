from typing import Union
from routes.routes import router
from fastapi import FastAPI

app = FastAPI()


app.include_router(router)

