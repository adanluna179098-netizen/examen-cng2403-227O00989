from pathlib import Path
import nbformat as nbf

base = Path(__file__).resolve().parent.parent
nb = nbf.v4.new_notebook()
cells = []

cells.append(nbf.v4.new_markdown_cell("""# Examen práctico 3 — Análisis comercial y modelo de demanda

**Adan Gonzalez Luna — Matrícula 227O00989 — Grupo 08AS**

Este notebook realiza la etapa C (preparación de datos y reporte) y la etapa D (creación automatizada del modelo).
"""))

cells.append(nbf.v4.new_code_cell("""from pathlib import Path
import json
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

pd.set_option('display.width', 120)
print('Archivos en el directorio:', sorted(p.name for p in Path('.').iterdir() if p.is_file() and p.suffix in ['.csv', '.ipynb']))
"""))

cells.append(nbf.v4.new_code_cell("""# C.1 Limpieza de datos
original = pd.read_csv('ventas_original.csv')
print('Filas antes de la limpieza:', len(original))
print('Columnas originales:', list(original.columns))
print('\\nRegistros con id duplicado:')
print(original[original.duplicated('id', keep=False)].to_string(index=False))
print('\\nRegistros con visitas_prev faltante:')
print(original[original['visitas_prev'].isna()].to_string(index=False))

df = original.drop_duplicates(subset='id', keep='first').copy()
df = df.dropna(subset=['visitas_prev']).copy()
df['sucursal'] = df['sucursal'].astype(str).str.strip().str.title()
columnas_numericas = ['visitas_prev', 'unidades_prev', 'precio', 'demanda_alta']
df[columnas_numericas] = df[columnas_numericas].apply(pd.to_numeric, errors='coerce')
df = df.reset_index(drop=True)

print('\\nSucursales normalizadas:', sorted(df['sucursal'].unique()))
print('Tipos de columnas numéricas:')
print(df[columnas_numericas].dtypes.to_string())
print('\\nFilas después de la limpieza:', len(df))

df.to_csv('ventas_limpias.csv', index=False)
print('Archivo exportado: ventas_limpias.csv')
display(df)
"""))

cells.append(nbf.v4.new_code_cell("""# C.2 Indicadores
df['ingreso_previo'] = df['unidades_prev'] * df['precio']
unidades_totales = int(df['unidades_prev'].sum())
ingreso_total = int(df['ingreso_previo'].sum())
pct_demanda_alta = round(float(df['demanda_alta'].mean()) * 100, 2)

print('Unidades previas totales:', unidades_totales)
print('Ingreso previo total:', ingreso_total)
print('Porcentaje de observaciones con demanda alta:', pct_demanda_alta, '%')
print('Conteo de demanda alta:')
print(df['demanda_alta'].value_counts().sort_index().to_string())

df.to_csv('ventas_limpias.csv', index=False)
"""))

cells.append(nbf.v4.new_code_cell("""# C.3 Reporte con dos gráficas
ingreso_por_sucursal = df.groupby('sucursal')['ingreso_previo'].sum().sort_values()
conteo_demanda = df['demanda_alta'].map({0: 'No alta', 1: 'Alta'}).value_counts().reindex(['Alta', 'No alta'])

conclusion = ('La sucursal Norte genera el mayor ingreso previo y la demanda alta y no alta '
              'están equilibradas en la muestra (50 % cada una).')

fig, axes = plt.subplots(1, 2, figsize=(13, 5))
axes[0].bar(ingreso_por_sucursal.index, ingreso_por_sucursal.values, color='#2e8bc0')
axes[0].set_title('Ingreso previo total por sucursal')
axes[0].set_xlabel('Sucursal')
axes[0].set_ylabel('Ingreso previo (unidades monetarias)')
for i, v in enumerate(ingreso_por_sucursal.values):
    axes[0].text(i, v, str(int(v)), ha='center', va='bottom')

axes[1].bar(conteo_demanda.index, conteo_demanda.values, color=['#2a9d8f', '#e76f51'])
axes[1].set_title('Observaciones según demanda')
axes[1].set_xlabel('Nivel de demanda')
axes[1].set_ylabel('Número de observaciones')
for i, v in enumerate(conteo_demanda.values):
    axes[1].text(i, v, str(int(v)), ha='center', va='bottom')

fig.suptitle('Reporte de demanda — Adan Gonzalez Luna (227O00989)\\n' + conclusion, fontsize=11)
fig.tight_layout(rect=(0, 0, 1, 0.88))
fig.savefig('reporte.pdf', bbox_inches='tight')
fig.savefig('reporte.png', bbox_inches='tight', dpi=130)
plt.show()
print('Conclusión:', conclusion)
print('Reporte exportado: reporte.pdf y reporte.png')
"""))

cells.append(nbf.v4.new_markdown_cell("""**Herramienta cloud de visualización:** se usaría Google Drive en modo privado, compartiendo únicamente `reporte.pdf` mediante un enlace con acceso restringido a cuentas designadas y sin publicar el CSV ni contratar servicios adicionales. Google Colab permite generar el reporte y guardarlo directamente en Drive.\n"""))

cells.append(nbf.v4.new_code_cell("""# D.1 Preparación de entradas del modelo
datos = pd.read_csv('ventas_limpias.csv')
columnas_usadas = ['visitas_prev', 'unidades_prev', 'precio', 'demanda_alta']
print('Valores nulos en columnas utilizadas:')
print(datos[columnas_usadas].isna().sum().to_string())

X = datos[['visitas_prev', 'unidades_prev', 'precio']]
y = datos['demanda_alta']
print('\\nExcluidas del modelo: id, sucursal e ingreso_previo')
print('Forma de X:', X.shape, '| Forma de y:', y.shape)
"""))

cells.append(nbf.v4.new_code_cell("""# D.2 División entrenamiento (75 %) y prueba reservada (25 %)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)
print('Registros de entrenamiento:', len(X_train))
print('Registros de prueba reservada:', len(X_test))
print('Clases en entrenamiento:\\n' + y_train.value_counts().sort_index().to_string())
print('Clases en prueba:\\n' + y_test.value_counts().sort_index().to_string())
print('La prueba NO se usa para elegir el modelo.')
"""))

cells.append(nbf.v4.new_code_cell("""# D.3 y D.4 Comparación automática y selección del modelo
algoritmos = [
    ('Árbol de decisión', DecisionTreeClassifier(random_state=42)),
    ('Random Forest', RandomForestClassifier(n_estimators=100, random_state=42)),
]

resultados = []
for nombre, estimador in algoritmos:
    puntuaciones = cross_val_score(estimador, X_train, y_train, cv=3, scoring='accuracy')
    resultados.append({
        'algoritmo': nombre,
        'accuracy_medio': round(float(puntuaciones.mean()), 4),
        'pliegues': [round(float(s), 4) for s in puntuaciones],
    })

tabla = pd.DataFrame(resultados)[['algoritmo', 'accuracy_medio']]
display(tabla)

# max() conserva el primero de la lista en caso de empate
ganador = max(resultados, key=lambda r: r['accuracy_medio'])
modelo_seleccionado = next(est for nombre, est in algoritmos if nombre == ganador['algoritmo'])
modelo_seleccionado.fit(X_train, y_train)

print('Modelo seleccionado:', ganador['algoritmo'])
print('Exactitud media en validación cruzada:', ganador['accuracy_medio'])
print('Detalle de pliegues:', ganador['pliegues'])
print('El conjunto de prueba permanece reservado:', len(y_test), 'registros')

Path('resultados_modelo.json').write_text(
    json.dumps({'resultados': resultados, 'seleccionado': ganador['algoritmo']}, ensure_ascii=False, indent=2),
    encoding='utf-8'
)
"""))

cells.append(nbf.v4.new_markdown_cell("""### Conclusión D

Se compararon dos clasificadores con validación cruzada de tres particiones sobre el conjunto de entrenamiento. Se entrenó con todos los datos de entrenamiento el modelo de mayor exactitud media; en empate se conserva el primero de la lista. El conjunto de prueba queda reservado para una evaluación posterior, sin uso en la selección.\n"""))

nb['cells'] = cells
nb['metadata'] = {
    'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'},
    'language_info': {'name': 'python', 'version': '3.12.10'},
}
nbf.write(nb, base / 'modelo.ipynb')
print('Notebook creado:', base / 'modelo.ipynb')
