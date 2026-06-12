from app.builder import build_app

app = build_app()


@app.get("/")
def read_root():
    return {"message": "Hello, World!"}
