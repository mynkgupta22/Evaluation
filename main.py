
from fastapi import FastAPI
from routers import auth_router, admin_router, user_router

app = FastAPI()

app.include_router(auth_router)
app.include_router(admin_router)
app.include_router(user_router)
@app.get("/")
async def root():
    return {"message": "Welcome to the Movie Ticket Booking System API"}    

#create all tables
from database import Base, engine
Base.metadata.create_all(bind=engine)

def main():
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

