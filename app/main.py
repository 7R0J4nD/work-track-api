from fastapi import FastAPI
from app.database.database import engine, Base
from app.routers import employees, tasks, reports, notifications, ratings

# Créer les tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="WorkTrack API",
    description="API de gestion des employés et de leurs tâches",
    version="1.0.0"
)

# Inclusion des routeurs
app.include_router(employees.router, prefix="/employees", tags=["Employés"])
app.include_router(tasks.router, prefix="/tasks", tags=["Tâches"])
app.include_router(reports.router, prefix="/reports", tags=["Rapports"])
app.include_router(notifications.router, prefix="/notifications", tags=["Notifications"])
app.include_router(ratings.router, prefix="/ratings", tags=["Évaluations"])

@app.get("/")
def root():
    return {
        "message": "Bienvenue sur WorkTrack API",
        "docs": "/docs",
        "redoc": "/redoc"
    }