import pandas as pd

# Ruta del CSV
ruta_csv = r"C:\Users\KarenBenzi\OneDrive - Grupo L\Escritorio\Consolidado\consolidado.csv"

# Cargar el CSV
df = pd.read_csv(ruta_csv, sep=";")

# Eliminar espacios al inicio/final de nombres de columnas
df.columns = df.columns.str.strip()

# Limpiar la columna de facturación (quitar $, puntos y convertir coma decimal a punto)
df['FACTURACION'] = df['FACTURACION'].str.replace(r'[\$\.]', '', regex=True).str.replace(',', '.').astype(float)

# Rubros que nos interesan
rubros = ['DESAYUNO/MERIENDA', 'ALMUERZO/CENA', 'REFRIGERIO']

# Filtrar solo los rubros que nos interesan
df_filtrado = df[df['RUBRO CORRECTO'].str.strip().isin(rubros)]

# Obtener índice del servicio con facturación máxima por cliente y rubro
idx = df_filtrado.groupby(['CC', 'RUBRO CORRECTO'])['FACTURACION'].idxmax()

# Seleccionar esos registros
df_max = df_filtrado.loc[idx]

# Mostrar resultado final 
resultado = df_max[['CC', 'RUBRO CORRECTO', 'NOMBRE SERVICIO', 'FACTURACION', 'CONCAT']].sort_values(['CC', 'RUBRO CORRECTO'])
print(resultado)

# Guardar a un nuevo CSV
resultado.to_csv(r"C:\Users\KarenBenzi\OneDrive - Grupo L\Escritorio\Consolidado\max_facturacion_por_rubro.csv", index=False)
