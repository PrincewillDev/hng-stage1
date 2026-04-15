from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Api is running"}

@app.get("/health")
def health():
    return {"message": "healthy"}

@app.get("/me")
def profile():
    return {
        "name": "Elebhose Princewill",
        "email": "princewillfidelis1@gmail.com",
        "github": "https://github.com/PrincewillDev"
    }