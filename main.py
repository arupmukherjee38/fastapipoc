import uvicorn
from controller import app

if __name__ == "__main__":
    uvicorn.run(app=app)