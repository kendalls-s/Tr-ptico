# =============================================
# TAREA: 10 GRÁFICOS ESTADÍSTICOS EN PYTHON
# =============================================

import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

# ==============================
# 1. CARGA DE DATOS
# ==============================
file_path = r"C:\Users\Roberto\PythonProject1\Copia de BD_Diplomas_sector_estatal_y_privado_2014-2020.xlsx"
df = pd.read_excel(file_path, sheet_name="Diplomas 2014-2020")

print("Columnas disponibles:", df.columns.tolist())

plt.style.use('seaborn-v0_8-darkgrid')
plt.rcParams['figure.figsize'] = (10, 6)
plt.rcParams['axes.titlesize'] = 14

# Definir paleta de colores personalizada
COLORES = {
    'azul_oscuro': '#0c232f',
    'azul_medio': '#304b72',
    'turquesa': '#55939f',
    'verde_agua': '#559f88',
    'beige': '#d1d1ad'
}

# Función para guardar gráficos
def guardar_grafico(nombre):
    plt.savefig(f'{nombre}.png', dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Gráfico guardado: {nombre}.png")

# ==============================
# 1. GRÁFICO DE BARRAS HORIZONTALES
# ==============================
universidades = df['UNIVERSIDAD'].value_counts().head(10)
universidades.sort_values().plot(kind='barh', color=COLORES['turquesa'])
plt.title('Distribución de Diplomas por Universidad (Barras Horizontales)')
plt.xlabel('Cantidad de Diplomas')
plt.ylabel('Universidad')
plt.tight_layout()
guardar_grafico('01_barras_horizontales')

# ==============================
# 2. GRÁFICO DE BARRAS VERTICALES
# ==============================
df['AÑO'].value_counts().sort_index().plot(kind='bar', color=COLORES['azul_medio'])
plt.title('Cantidad de Diplomas Emitidos por Año (Barras Verticales)')
plt.xlabel('Año')
plt.ylabel('Cantidad')
plt.tight_layout()
guardar_grafico('02_barras_verticales')

# ==============================
# 3. GRÁFICO DE BARRAS SIMPLES
# ==============================
df['SEXO'].value_counts().plot(kind='bar', color=[COLORES['azul_medio'], COLORES['turquesa']])
plt.title('Distribución de Diplomas por Sexo (Barras Simples)')
plt.xlabel('Sexo')
plt.ylabel('Cantidad de Diplomas')
plt.tight_layout()
guardar_grafico('03_barras_simples')

# ==============================
# 4. GRÁFICO DE BARRAS COMPUESTAS (Apiladas)
# ==============================
pivot_apiladas = pd.crosstab(df['AÑO'], df['SEXO'])
pivot_apiladas.plot(kind='bar', stacked=True, color=[COLORES['azul_medio'], COLORES['turquesa']])
plt.title('Distribución por Sexo y Año (Barras Apiladas)')
plt.xlabel('Año')
plt.ylabel('Cantidad de Diplomas')
plt.legend(title='Sexo')
plt.tight_layout()
guardar_grafico('04_barras_apiladas')

# ==============================
# 5. GRÁFICO DE BARRAS COMPARATIVAS (Agrupadas)
# ==============================
pivot_agrupadas = pd.crosstab(df['AÑO'], df['SEXO'])
pivot_agrupadas.plot(kind='bar', color=[COLORES['azul_medio'], COLORES['turquesa']])
plt.title('Comparación de Diplomas por Sexo y Año (Barras Agrupadas)')
plt.xlabel('Año')
plt.ylabel('Cantidad de Diplomas')
plt.legend(title='Sexo')
plt.tight_layout()
guardar_grafico('05_barras_agrupadas')

# ==============================
# 6. GRÁFICO DE PIRÁMIDE (EDAD vs SEXO)
# ==============================
# Agrupamos edades en intervalos
bins = [15, 20, 25, 30, 35, 40, 45, 50, 60]
df['Grupo_Edad'] = pd.cut(df['EDAD'], bins=bins)

piramide = df.groupby(['Grupo_Edad', 'SEXO'], observed=True).size().unstack(fill_value=0)

# Usamos los nombres reales de las columnas
hombre_col = 'Hombre'
mujer_col = 'Mujer'

# Convertimos los intervalos a strings para el gráfico
categorias_edad = [str(intervalo) for intervalo in piramide.index]

plt.barh(categorias_edad, -piramide[hombre_col], color=COLORES['azul_medio'], label='Hombres')
plt.barh(categorias_edad, piramide[mujer_col], color=COLORES['turquesa'], label='Mujeres')
plt.title('Distribución de Diplomas por Grupo de Edad y Sexo (Pirámide)')
plt.xlabel('Cantidad de Diplomas')
plt.ylabel('Grupo de Edad')
plt.legend()
plt.tight_layout()
guardar_grafico('06_piramide_edad_sexo')

# ==============================
# 7. GRÁFICO DE PASTEL (CIRCULAR)
# ==============================
sector = df['SECTOR_UNIVERSITARIO'].value_counts()
sector.plot(kind='pie', autopct='%1.1f%%', startangle=90,
           colors=[COLORES['azul_medio'], COLORES['verde_agua']])
plt.title('Proporción de Diplomas por Sector Universitario')
plt.ylabel('')
plt.tight_layout()
guardar_grafico('07_pastel_sector')

# ==============================
# 8. GRÁFICO DE BARRAS 100 %
# ==============================
porcentaje = pd.crosstab(df['AÑO'], df['SEXO'], normalize='index') * 100
porcentaje.plot(kind='bar', stacked=True, color=[COLORES['azul_medio'], COLORES['turquesa']])
plt.title('Porcentaje de Diplomas por Sexo y Año (Barras 100%)')
plt.xlabel('Año')
plt.ylabel('Porcentaje (%)')
plt.legend(title='Sexo')
plt.tight_layout()
guardar_grafico('08_barras_100porciento')

# ==============================
# 9. GRÁFICO LINEAL
# ==============================
df.groupby('AÑO').size().plot(kind='line', marker='o', linewidth=2, color=COLORES['verde_agua'])
plt.title('Tendencia de Diplomas Emitidos por Año (Gráfico Lineal)')
plt.xlabel('Año')
plt.ylabel('Cantidad Total')
plt.tight_layout()
guardar_grafico('09_lineal_tendencia')

# ==============================
# 10. GRÁFICO DE ARAÑA (RADAR)
# ==============================
areas = df['AREA_CONOCIMIENTO'].value_counts().head(6)
labels = areas.index
values = areas.values

angles = np.linspace(0, 2 * np.pi, len(labels), endpoint=False).tolist()
values = np.concatenate((values, [values[0]]))
angles += angles[:1]

fig, ax = plt.subplots(subplot_kw={'projection': 'polar'})
ax.plot(angles, values, 'o-', linewidth=2, color=COLORES['azul_oscuro'])
ax.fill(angles, values, alpha=0.25, color=COLORES['turquesa'])
ax.set_thetagrids(np.degrees(angles[:-1]), labels)
plt.title('Distribución de Diplomas por Área de Conocimiento (Radar)')
plt.tight_layout()
guardar_grafico('10_radar_areas')

print("¡Todos los gráficos han sido generados y guardados exitosamente!")