param([string]$Titulo = "C y D - Resultados")
[Console]::Title = $Titulo
Write-Host "=== $Titulo ===" -ForegroundColor Cyan
$codigo = @'
import pandas as pd, json
o = pd.read_csv("ventas_original.csv")
d = pd.read_csv("ventas_limpias.csv")
print("C.1 Filas originales:", len(o), "| filas limpias:", len(d))
print("Ids duplicados eliminados:", int(o.duplicated("id").sum()))
print("Filas sin visitas_prev eliminadas:", int(o["visitas_prev"].isna().sum()))
print("Sucursales normalizadas:", sorted(d["sucursal"].unique()))
print("Tipos numericos:", {c: str(t) for c, t in d[["visitas_prev","unidades_prev","precio","demanda_alta"]].dtypes.items()})
print("\nC.1 Ventas limpias (inicio):")
print(d.head(6).to_string(index=False))
print("\nC.2 Indicadores:")
print("Unidades previas totales:", int(d["unidades_prev"].sum()))
print("Ingreso previo total:", int(d["ingreso_previo"].sum()))
print("Porcentaje demanda alta:", round(float(d["demanda_alta"].mean())*100, 2), "%")
print("\nC.3 Archivos del reporte: reporte.pdf, reporte.png")
print("Herramienta cloud: Google Drive privado, solo reporte.pdf, sin publicar datos")
r = json.load(open("resultados_modelo.json", encoding="utf-8"))
print("\nD.3 Comparacion automatica (validacion cruzada 3 particiones):")
for x in r["resultados"]:
    print(" ", x["algoritmo"], "-> accuracy medio", x["accuracy_medio"])
print("D.4 Modelo seleccionado:", r["seleccionado"])
'@
python -c $codigo
Write-Host "`n--- fin de la consulta ---" -ForegroundColor DarkGray
Start-Sleep -Seconds 90
