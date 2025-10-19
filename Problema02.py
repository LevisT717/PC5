import pandas as pd
import sqlite3
import smtplib
from email.message import EmailMessage

# -------------------------------
# 1. Lectura del dataset principal
# -------------------------------
url_vinos = "https://raw.githubusercontent.com/gdelgador/ProgramacionPython202401/main/Modulo5/src/winemag-data-130k-v2.csv"
df = pd.read_csv(url_vinos)

print(" Dataset cargado correctamente")
print("Número de filas y columnas:", df.shape)
print("Columnas disponibles:", df.columns.tolist())
print(df.head(3))


# -------------------------------
# 2. Renombrar columnas
# -------------------------------
df.rename(columns={
    "country": "pais",
    "points": "puntuacion",
    "price": "precio",
    "variety": "tipo_uva",
    "winery": "bodega"
}, inplace=True)

# -------------------------------
# 3. Crear nuevas columnas
# -------------------------------

# 3.1 Clasificación por rango de precio
df["rango_precio"] = pd.cut(df["precio"], 
                            bins=[0, 20, 50, 100, 1000],
                            labels=["Económico", "Medio", "Premium", "Lujo"])

# 3.2 Clasificación por calidad (según puntuación)
df["nivel_calidad"] = pd.cut(df["puntuacion"],
                             bins=[0, 84, 89, 94, 100],
                             labels=["Regular", "Buena", "Muy buena", "Excelente"])

# 3.3 Longitud del texto de descripción
df["longitud_descripcion"] = df["description"].astype(str).apply(len)

# -------------------------------
# 4. Agregar continente según país
# -------------------------------
url_continentes = "https://gist.githubusercontent.com/kintero/7d1db891401f56256c79/raw/a616fd0dda82c3f04d2e6e76c3870552ef6cf0c6/paises.csv"
df_cont = pd.read_csv(url_continentes)
df = df.merge(df_cont, left_on="pais", right_on="Country", how="left")
df.drop(columns=["Country"], inplace=True)

# -------------------------------
# 5. Generar reportes
# -------------------------------

#  Reporte 1: Mejores vinos por continente
reporte1 = df.groupby("Continent")[["puntuacion"]].mean().sort_values(by="puntuacion", ascending=False)

#  Reporte 2: Promedio de precio y cantidad de reviews por país
reporte2 = df.groupby("pais").agg({
    "precio": "mean",
    "puntuacion": "mean",
    "description": "count"
}).rename(columns={"description": "num_reviews"}).sort_values(by="precio", ascending=False)

#  Reporte 3: Conteo de vinos por tipo de uva y nivel de calidad
reporte3 = df.groupby(["tipo_uva", "nivel_calidad"]).size().reset_index(name="cantidad")

#  Reporte 4: Promedio de puntuación y precio por rango de precio
reporte4 = df.groupby("rango_precio")[["puntuacion", "precio"]].mean()

# -------------------------------
# 6. Exportar reportes a distintos formatos
# -------------------------------

# CSV
reporte1.to_csv("reporte1_mejores_vinos.csv")
# Excel
reporte2.to_excel("reporte2_precios_y_reviews.xlsx")
# SQLite
conn = sqlite3.connect("reportes_vino.db")
reporte3.to_sql("reporte3_calidad", conn, if_exists="replace", index=False)
conn.close()
# JSON
reporte4.to_json("reporte4_puntuacion_precio.json", orient="records")

print(" Reportes exportados correctamente a CSV, Excel, SQLite y JSON")

# -------------------------------
# 7. Enviar uno de los reportes por correo (opcional)
# -------------------------------

#  Configura tu correo antes de ejecutar
# Este ejemplo usa Gmail (necesitas activar contraseña de aplicación)

def enviar_reporte():
    remitente = "tucorreo@gmail.com"
    destinatario = "destinatario@gmail.com"
    asunto = "Reporte de vinos - Winemag"
    cuerpo = "Adjunto el reporte generado de análisis de vinos."

    msg = EmailMessage()
    msg["From"] = remitente
    msg["To"] = destinatario
    msg["Subject"] = asunto
    msg.set_content(cuerpo)

    with open("reporte1_mejores_vinos.csv", "rb") as f:
        msg.add_attachment(f.read(), maintype="application", subtype="csv", filename="reporte1_mejores_vinos.csv")

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(remitente, "tu_contraseña_de_aplicacion")
        smtp.send_message(msg)

    print(" Reporte enviado por correo con éxito")

# Descomenta si deseas enviar correo
# enviar_reporte()
