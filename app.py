# Importando o fastapi
from fastapi import FastAPI
# Immportando o userouter
from api.routes.routes import kiri_person_router


# Criando a nossa api
app = FastAPI()
app.include_router(kiri_person_router)
