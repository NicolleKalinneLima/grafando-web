from sqlmodel import Field, SQLModel


class Mapa(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    nome: str


class Ponto(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    mapa_id: int = Field(foreign_key="mapa.id")
    nome: str
    x: float = 0
    y: float = 0


class Conexao(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    mapa_id: int = Field(foreign_key="mapa.id")
    origem_id: int = Field(foreign_key="ponto.id")
    destino_id: int = Field(foreign_key="ponto.id")
    custo: float

class PontoCriar(SQLModel):
    nome: str
    x: float = 0
    y: float = 0