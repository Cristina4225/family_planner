import json
import os
from models import Hijo, Actividad

DATA_FILE = "family_planner_data.json"

def guardar_datos(hijos_lista):
    datos_exportar = [hijo.to_dict() for hijo in hijos_lista]
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(datos_exportar, f, indent=4, ensure_ascii=False)

def cargar_datos():
    hijos_lista = []
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                datos_importar = json.load(f)
                for item in datos_importar:
                    hijo = Hijo(item["nombre"], item["edad"], item["curso"])
                    for act_data in item["actividades"]:
                        act = Actividad(act_data["nombre"], act_data["dia"], act_data["horario"])
                        hijo.actividades.append(act)
                    hijos_lista.append(hijo)
        except Exception:
            pass
        return hijos_lista
    
#===========================================================================================================
#Funciones JSON para usuarios
#===========================================================================================================
USUARIOS_FILE = "usuarios.json"

def cargar_usuarios():
#Si el archivo no existe, devolvemos un usuario por defecto
    if not os.path.exists(USUARIOS_FILE):
        return {"admin": "admin123"}
#Si existe,abrimos el archivo y leemos el diciionario JSON
    try:
        with open(USUARIOS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return {"admin": "admin123"}
    
def guardar_usuario(usuario,contrasenia):
#Primero cargamos los usuarios que ya existen para no borrarlos
    usuarios = cargar_usuarios()

#Agregamos el nuevo usuario al diccionario
    usuarios[usuario] = contrasenia

#Guardamos el diccionario actualizado en el archivo
    with open(USUARIOS_FILE, "w", encoding="utf-8") as f:
        json.dump(usuarios, f, indent=4, ensure_ascii=False)
    

          
        
     