from fastapi import FastAPI

from app.api.routers import notificacoes

app = FastAPI(title="Serviço de Notificações - PoC")
app.include_router(notificacoes.router)
