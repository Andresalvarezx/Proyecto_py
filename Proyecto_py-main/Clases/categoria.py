from database.conexion import obtener_conexion

class Categoria:
    def __init__(self, nombre):
        self.nombre = nombre

    def crear(self):
        conexion = obtener_conexion()
        with conexion.cursor() as cursor:
            cursor.execute(
                "INSERT INTO Categoria (nombre) VALUES (%s)",
                (self.nombre,)
            )
        conexion.commit()
        conexion.close()




# filepath: PROYECTO_PY/Clases/categoria.py
from database.conexion import obtener_conexion

class Usuario:
    def __init__(self, nombre, email, telefono):
        self.nombre = nombre
        self.email = email
        self.telefono = telefono

    def crear(self):
        conexion = obtener_conexion()
        with conexion.cursor() as cursor:
            cursor.execute(
                "INSERT INTO Usuario (nombre, email, telefono) VALUES (%s, %s, %s)",
                (self.nombre, self.email, self.telefono)
            )
        conexion.commit()
        conexion.close()