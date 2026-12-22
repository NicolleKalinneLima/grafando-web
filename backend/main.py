from contextlib import asynccontextmanager
from typing import Annotated

from database import criar_tabelas, get_session
from fastapi import Depends, FastAPI
from models import Mapa
from sqlmodel import Session, select


@asynccontextmanager
async def lifespan(app: FastAPI):
    criar_tabelas()
    yield


app = FastAPI(title="Grafando Web", lifespan=lifespan)


@app.post("/mapas")
def criar_mapa(mapa: Mapa, session: Annotated[Session, Depends(get_session)]):
    session.add(mapa)
    session.commit()
    session.refresh(mapa)
    return mapa


@app.get("/mapas")
def listar_mapas(session: Annotated[Session, Depends(get_session)]):
    return session.exec(select(Mapa)).all()