from contextlib import asynccontextmanager
from typing import Annotated

from database import criar_tabelas, get_session
from fastapi import Depends, FastAPI, HTTPException
from models import Conexao, ConexaoCriar, Mapa, Ponto, PontoCriar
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


@app.get("/mapas/{mapa_id}")
def ver_mapa(mapa_id: int, session: Annotated[Session, Depends(get_session)]):
    mapa = session.get(Mapa, mapa_id)
    if mapa is None:
        raise HTTPException(status_code=404, detail="Mapa não encontrado")

    return mapa


@app.delete("/mapas/{mapa_id}")
def apagar_mapa(mapa_id: int, session: Annotated[Session, Depends(get_session)]):
    mapa = session.get(Mapa, mapa_id)
    if mapa is None:
        raise HTTPException(status_code=404, detail="Mapa não encontrado")

    session.delete(mapa)
    session.commit()

    return {"mensagem": "Mapa apagado"}


@app.post("/mapas/{mapa_id}/pontos")
def adicionar_ponto(
    mapa_id: int,
    dados: PontoCriar,
    session: Annotated[Session, Depends(get_session)],
):
    mapa = session.get(Mapa, mapa_id)
    if mapa is None:
        raise HTTPException(status_code=404, detail="Mapa não encontrado")
    ponto = Ponto(mapa_id=mapa_id, nome=dados.nome, x=dados.x, y=dados.y)

    session.add(ponto)
    session.commit()
    session.refresh(ponto)
    return ponto

@app.post("/mapas/{mapa_id}/conexoes")
def adicionar_conexao(
    mapa_id: int,
    dados: ConexaoCriar,
    session: Annotated[Session, Depends(get_session)],
):
    mapa = session.get(Mapa, mapa_id)
    if mapa is None:
        raise HTTPException(status_code=404, detail="Mapa não encontrado")

    origem = session.get(Ponto, dados.origem_id)
    destino = session.get(Ponto, dados.destino_id)

    if origem is None or origem.mapa_id != mapa_id:
        raise HTTPException(status_code=404, detail="Ponto de origem não encontrado neste mapa")
    if destino is None or destino.mapa_id != mapa_id:
        raise HTTPException(status_code=404, detail="Ponto de destino não encontrado neste mapa")
    conexao = Conexao(  mapa_id=mapa_id,origem_id=dados.origem_id,destino_id=dados.destino_id,custo=dados.custo,)

    session.add(conexao)
    session.commit()
    session.refresh(conexao)
    return conexao
    

    