#EJERCICIO 01

# Importar librerías
import pandas as pd

# Cargar dataset
df_airbnb = pd.read_csv("./data/airbnb.csv")

# Mostrar primeras filas
df_airbnb.head()

# Información general del dataset
print("Dimensiones del dataset:", df_airbnb.shape)
print("\nColumnas disponibles:\n", df_airbnb.columns.tolist())
print("\nTipos de datos:\n")
print(df_airbnb.dtypes)

# Estadísticas básicas
df_airbnb.describe()

# Comprobar si hay valores nulos
df_airbnb.isnull().sum()

# Distribución por tipo de habitación
df_airbnb["room_type"].value_counts()

# Distribución por barrio
df_airbnb["neighborhood"].value_counts().head(10)



#EJERCICIO 02
#CASO 01

alicia_df = (
    df_airbnb[
        (df_airbnb["reviews"] > 10) &
        (df_airbnb["overall_satisfaction"] > 4) &
        (df_airbnb["bedrooms"] >= 2)
    ]
    .sort_values(by=["overall_satisfaction", "reviews"], ascending=[False, False])
    .head(3)
)

print("Opciones para Alicia y su familia:")
alicia_df


#CASO 02

roberto_clara_df = df_airbnb[df_airbnb["room_id"].isin([97503, 90387])]
print("Propiedades de Roberto y Clara:")
roberto_clara_df

# Guardar en Excel
roberto_clara_df.to_excel("roberto.xls", index=False)
print("Archivo 'roberto.xls' guardado correctamente.")


#CASO 03

# Crear columna auxiliar para ordenar 'Shared room' primero
df_airbnb["preferencia_diana"] = df_airbnb["room_type"].apply(lambda x: 0 if x == "Shared room" else 1)

diana_df = (
    df_airbnb[df_airbnb["price"] <= 50]
    .sort_values(by=["preferencia_diana", "price", "overall_satisfaction"], ascending=[True, True, False])
    .head(10)
)

print("Opciones para Diana:")
diana_df[["room_id", "room_type", "neighborhood", "price", "overall_satisfaction"]]


#EJERCICIO 03

group1 = df_airbnb.groupby("room_type")["price"].mean().reset_index().sort_values("price")
group1


group2 = (
    df_airbnb.groupby("neighborhood")["overall_satisfaction"]
    .mean()
    .reset_index()
    .sort_values("overall_satisfaction", ascending=False)
    .head(10)
)
group2
