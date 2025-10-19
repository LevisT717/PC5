
# 1. Importamos librerías necesarias
import pandas as pd
from pymongo import MongoClient

# ============================================
# 2. Leer el archivo YouTube
# ============================================

#  IMPORTANTE:
# Descarga primero el archivo desde: https://netsg.cs.sfu.ca/youtubedata/
# (por ejemplo, "youtube-new/GBvideos.txt" o el archivo 0333.zip)
# Asegúrate de colocar el archivo .txt en la misma carpeta que este notebook.

# Leer archivo con separador de tabulación
df = pd.read_csv("youtube_data.txt", sep="\t", header=None)

# Asignar nombres de columnas según el problema
df.columns = [
    "video_id", "uploader", "age", "category", "length", "views", 
    "rate", "ratings", "comments", "related_IDs"
]

# Mostrar información general
print(" Archivo cargado correctamente")
print("Número de filas y columnas:", df.shape)
print("Columnas disponibles:", df.columns.tolist())

# ============================================
# 3. Filtrado de datos
# ============================================

# Seleccionamos las columnas que necesitamos
df_filtrado = df[["video_id", "age", "category", "views", "rate"]]

# Eliminamos posibles filas vacías
df_filtrado = df_filtrado.dropna()

# Ejemplo de filtrado básico: seleccionar solo videos de cierta categoría (por ejemplo "Music")
df_music = df_filtrado[df_filtrado["category"] == "Music"]

# Mostrar algunas filas
print("\n Ejemplo de videos filtrados por categoría 'Music':")
print(df_music.head())

# ============================================
# 4. Procesamiento en MongoDB
# ============================================

# Conectarse a MongoDB (asegúrate de tenerlo instalado y ejecutándose)
client = MongoClient("mongodb://localhost:27017/")

# Crear base de datos y colección
db = client["youtube_db"]
coleccion = db["sunat_info"]  # Puedes cambiar el nombre si deseas

# Exportar los datos filtrados a MongoDB
data_dict = df_filtrado.to_dict("records")
coleccion.insert_many(data_dict)

print("\n Datos exportados correctamente a MongoDB")
print("Base de datos: youtube_db")
print("Colección: sunat_info")

# ============================================
# 5. Mostrar contenido cargado
# ============================================

# Mostrar un ejemplo de registros almacenados
print("\n🔍 Ejemplo de datos almacenados en MongoDB:")
for doc in coleccion.find().limit(5):
    print(doc)
