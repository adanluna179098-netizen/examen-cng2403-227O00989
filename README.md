# Portal de análisis comercial — Examen práctico 3

Repositorio de la evidencia del examen práctico 3 de *Herramientas en Nube*.
Incluye el portal web contenerizado, el reporte de demanda y el clasificador automático.

**Autor:** Adan Gonzalez Luna  
**Matrícula:** 227O00989  
**Grupo:** 08AS

## Estructura

- `index.html`: portal con tres espacios para indicadores de ventas/demanda.
- `Dockerfile`: imagen basada en `nginx:1.27-alpine`.
- `arquitectura.md`: propuesta de clúster (plano de control, 2 workers, 3 réplicas y servicio).
- `ventas_original.csv` / `ventas_limpias.csv`: datos sintéticos y su versión depurada.
- `reporte.pdf`: indicadores y dos gráficas.
- `modelo.ipynb`: notebook ejecutado con comparación y selección automática de modelos.
- `evidencias/`: capturas reales organizadas por etapas y PDF final de evidencias.

## Ejecutar el portal

```bash
docker build -t portal-analisis-cng2403:227o00989 .
docker run -d --name portal-cng2403-8084 -p 8084:80 portal-analisis-cng2403:227o00989
docker run -d --name portal-cng2403-8085 -p 8085:80 portal-analisis-cng2403:227o00989
```

Abrir <http://localhost:8084> y <http://localhost:8085>.

Se usaron los puertos 8084 y 8085 porque 8081/8082 ya estaban ocupados por otros contenedores en el equipo.
