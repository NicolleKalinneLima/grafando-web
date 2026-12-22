from sqlmodel import Session, SQLModel, create_engine

engine = create_engine(
    "sqlite:///grafando.db",
    connect_args={"check_same_thread": False},
)


def criar_tabelas():
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session