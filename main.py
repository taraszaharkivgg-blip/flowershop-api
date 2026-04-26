from fastapi import FastAPI

app = FastAPI()

@app.post('/')
def root():
    return {
        'massage': 'Flower API works!'
    }