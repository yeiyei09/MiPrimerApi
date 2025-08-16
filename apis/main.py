from fastapi import FastAPI

app = FastAPI()

#ruta raiz
app.get("/")
def read_root():
    return {"message" : "Hello World"}

#ruta para obtener un saludo personalizado
@app.get("/saludo/{nombre}")
def get_saludo(nombre: str):
    return{"message": f"hola, {nombre}"}


    