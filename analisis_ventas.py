import pandas as pd
import matplotlib.pyplot as plt

# --- 1. CARGA Y LIMPIEZA ---
try:
    df = pd.read_csv('ventas_odoo_simulado.csv')
except FileNotFoundError:
    print("ERROR: No se encuentra el archivo 'ventas_odoo_simulado.csv'. Guárdalo primero.")
    exit()

# Convertir fecha y números
df['Fecha_Pedido'] = pd.to_datetime(df['Fecha_Pedido'])
cols_num = ['Cantidad', 'Precio_Unitario', 'Total_Linea']
for col in cols_num:
    df[col] = pd.to_numeric(df[col], errors='coerce')

df.dropna(subset=cols_num, inplace=True)

# Crear columnas de tiempo
df['Mes'] = df['Fecha_Pedido'].dt.month
df['Año'] = df['Fecha_Pedido'].dt.year

# --- 2. ANÁLISIS ---
# Filtramos solo lo confirmado
df_ventas = df[df['Estado_Pedido'] == 'Confirmado'].copy()

print("--- RESULTADOS DEL ANÁLISIS ---")
# Ventas totales
ventas_mensuales = df_ventas.groupby(['Año', 'Mes'])['Total_Linea'].sum()
print(f"Ventas Mensuales:\n{ventas_mensuales}\n")

# Top Productos
top_productos = df_ventas.groupby('Producto')['Total_Linea'].sum().nlargest(5)
print(f"Top 5 Productos (Valor):\n{top_productos}\n")

# Top Clientes
top_clientes = df_ventas.groupby('Cliente')['Total_Linea'].sum().nlargest(5)
print(f"Top 5 Clientes:\n{top_clientes}\n")

# Comerciales
rendimiento_comercial = df_ventas.groupby('Comercial')['Total_Linea'].sum().sort_values(ascending=False)
print(f"Rendimiento Comercial:\n{rendimiento_comercial}\n")

# Distribución Estados (usamos el df completo)
estados_dist = df['Estado_Pedido'].value_counts()

# --- 3. VISUALIZACIÓN  ---
plt.style.use('ggplot')

# Figura combinada 
fig, axes = plt.subplots(2, 2, figsize=(15, 10))
plt.subplots_adjust(hspace=0.4)

# Gráfico 1: Línea temporal
ventas_mensuales.plot(kind='line', marker='o', ax=axes[0,0], title='Tendencia Ventas Mensuales')
axes[0,0].set_ylabel('Euros (€)')

# Gráfico 2: Barras Productos
top_productos.plot(kind='bar', color='skyblue', ax=axes[0,1], title='Top 5 Productos (Ingresos)')
axes[0,1].set_ylabel('Euros (€)')

# Gráfico 3: Barras Comerciales
rendimiento_comercial.plot(kind='bar', color='lightgreen', ax=axes[1,0], title='Ventas por Comercial')
axes[1,0].set_ylabel('Euros (€)')

# Gráfico 4: Pastel Estados
axes[1,1].pie(estados_dist, labels=estados_dist.index, autopct='%1.1f%%', startangle=90)
axes[1,1].set_title('Distribución de Estados')

# Guardar
nombre_img = 'dashboard_ventas_script.png'
plt.savefig(nombre_img)
plt.close() # Importante en scripts para liberar memoria

print(f"GRÁFICO GUARDADO: Se ha generado el archivo '{nombre_img}' correctamente.")