from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.image import imread

base = Path(__file__).resolve().parent.parent
evidencias = base / "evidencias"
salida = base / "Evidencias_Adan_Gonzalez_Luna_227O00989.pdf"

secciones = [
    ("A. Contenedores y orquestación", [
        "A01_imagen_contenedores.png", "A02_navegador_8084.png", "A03_navegador_8085.png",
        "A04_un_det.png", "A05_8084_sigue_activo.png", "A06_8085_caido.png",
        "A07_recuperados.png", "A08_8085_recuperado.png", "A09_arquitectura.png",
    ]),
    ("B. Repositorios y control de versiones", [
        "B01_commit_inicial.png", "B02_repositorio_remoto.png", "B03_issue.png",
        "B04_rama_issue.png", "B05_commits_rama.png", "B06_pull_request.png",
        "B07_archivos_revisados.png", "B08_comentario_revision.png",
        "B09_pull_request_mergeado.png", "B10_main_actualizado.png",
        "B11_repositorio_desechable_antes.png", "B12_copia_local_antes.png",
        "B13_repositorio_desechable_despues.png", "B14_copia_local_despues.png",
        "B15_url_desechable_404.png",
    ]),
    ("C. Preparación de datos y reporte", [
        "C01_resultados_consola.png", "C02_reporte_pdf.png", "C03_reporte_png.png",
    ]),
    ("D. Creación automatizada de un modelo", [
        "D01_notebook_ejecutado.png", "D02_modelo_seleccionado.png",
    ]),
]

with PdfPages(salida) as pdf:
    fig = plt.figure(figsize=(11.69, 8.27))
    fig.text(0.5, 0.82, "Examen práctico 3 — Herramientas en Nube", ha="center", fontsize=24, weight="bold")
    fig.text(0.5, 0.72, "Evidencias A, B, C y D", ha="center", fontsize=17)
    fig.text(0.5, 0.60, "Adan Gonzalez Luna", ha="center", fontsize=20)
    fig.text(0.5, 0.54, "Matrícula: 227O00989   |   Grupo: 08AS", ha="center", fontsize=14)
    fig.text(0.5, 0.46, "Instituto Tecnológico Superior de Xalapa", ha="center", fontsize=13)
    fig.text(0.5, 0.38, "Repositorio principal:", ha="center", fontsize=12)
    fig.text(0.5, 0.34, "https://github.com/adanluna179098-netizen/examen-cng2403-227O00989", ha="center", fontsize=11, color="#1a5f9e")
    fig.text(0.5, 0.18, "Capturas reales tomadas en este equipo, ordenadas por etapa.", ha="center", fontsize=11, color="#555555")
    plt.axis("off")
    pdf.savefig(fig)
    plt.close(fig)

    for titulo, imagenes in secciones:
        fig = plt.figure(figsize=(11.69, 8.27))
        fig.text(0.5, 0.55, titulo, ha="center", fontsize=22, weight="bold")
        fig.text(0.5, 0.47, f"{len(imagenes)} capturas", ha="center", fontsize=13, color="#555555")
        plt.axis("off")
        pdf.savefig(fig)
        plt.close(fig)

        for nombre in imagenes:
            ruta = evidencias / nombre
            if not ruta.exists():
                print("Falta:", ruta)
                continue
            img = imread(ruta)
            h, w = img.shape[:2]
            escala = min(10.8 / w, 6.9 / h)
            fig = plt.figure(figsize=(11.69, 8.27))
            ax = fig.add_axes([0.045, 0.10, 0.91, 0.81])
            ax.imshow(img)
            ax.set_title(nombre, fontsize=11, color="#333333")
            ax.axis("off")
            fig.text(0.5, 0.045, "Adan Gonzalez Luna · Matrícula 227O00989", ha="center", fontsize=9, color="#666666")
            pdf.savefig(fig)
            plt.close(fig)

print("PDF generado:", salida, salida.stat().st_size, "bytes")
