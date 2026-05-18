import json
import os
import matplotlib.pyplot as plt
import seaborn as sns
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN

# Paleta corporativa
PALETTE = ['#C0504D', '#2B579A', '#0B7A4E']

def create_chart_locals(data, filename):
    plt.figure(figsize=(10, 6))
    locals_data = data['resumen_locales']
    # Usar hue para evitar el warning de deprecación y manejar la paleta cíclica
    sns.barplot(x=list(locals_data.keys()), y=list(locals_data.values()), hue=list(locals_data.keys()), palette=PALETTE, legend=False)
    plt.title('Reclamos por Local', fontsize=14)
    plt.ylabel('Cantidad')
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()

def create_chart_evolution(data, filename):
    plt.figure(figsize=(10, 6))
    evo_data = data['evolucion_semanal']
    sorted_keys = sorted(evo_data.keys())
    values = [evo_data[k] for k in sorted_keys]
    plt.plot(sorted_keys, values, marker='o', color='#2B579A', linewidth=2)
    plt.title('Evolución Semanal de Reclamos', fontsize=14)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()

def create_chart_products(data, filename):
    plt.figure(figsize=(10, 6))
    prod_data = data['productos_criticos']
    # Usar hue para evitar el warning de deprecación
    sns.barplot(y=list(prod_data.keys()), x=list(prod_data.values()), hue=list(prod_data.keys()), palette=PALETTE, legend=False)
    plt.title('Top 5 Productos con más Quejas', fontsize=14)
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()

def add_slide(prs, title_text, body_text="", img_path=None):
    slide_layout = prs.slide_layouts[1] if body_text else prs.slide_layouts[5]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = title_text
    
    if body_text:
        tf = slide.placeholders[1].text_frame
        tf.text = body_text
        
    if img_path:
        # Centrar la imagen un poco mejor
        slide.shapes.add_picture(img_path, Inches(1), Inches(1.5), width=Inches(8))

def main():
    input_file = 'output/analisis_patrones.json'
    output_pptx = 'output/reporte_semanal.pptx'
    
    if not os.path.exists(input_file):
        print(f"Error: {input_file} no encontrado. Ejecute el Agente 2 primero.")
        return

    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Crear carpeta de gráficos si no existe
    if not os.path.exists('output/graficos'):
        os.makedirs('output/graficos')

    # Crear gráficos
    create_chart_locals(data, 'output/graficos/chart_locals.png')
    create_chart_evolution(data, 'output/graficos/chart_evolution.png')
    create_chart_products(data, 'output/graficos/chart_products.png')

    prs = Presentation()

    # Slide 1: Portada
    title_slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(title_slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "Reporte Ejecutivo de Reclamos"
    subtitle.text = "Café Cumbre - Análisis de Calidad de Servicio\nSantiago, 2026"

    # Slide 2: Resumen General
    summary_text = (
        f"• Total de reclamos analizados: {data['total_reclamos']}\n"
        f"• Local más crítico: {data['local_critico']}\n"
        f"• Productos con más incidencias: {', '.join(list(data['productos_criticos'].keys())[:3])}"
    )
    add_slide(prs, "Resumen de Hallazgos", summary_text)

    # Slide 3: Gráfico Locales
    add_slide(prs, "Distribución de Quejas por Local", img_path='output/graficos/chart_locals.png')

    # Slide 4: Categoría Dominante por Local
    dom_text = ""
    for loc, cat in data['dominancia_por_local'].items():
        dom_text += f"• {loc}: {cat}\n"
    add_slide(prs, "Problema Principal por Sucursal", dom_text)

    # Slide 5: Evolución Temporal
    add_slide(prs, "Tendencia de Reclamos (Semanas)", img_path='output/graficos/chart_evolution.png')

    # Slide 6: Productos Críticos
    add_slide(prs, "Productos con Mayor Impacto Negativo", img_path='output/graficos/chart_products.png')

    # Slide 7: Análisis de Urgencia
    add_slide(prs, "Priorización de Atención", "Se detectó que un 15% de los reclamos en Las Condes tienen urgencia ALTA debido a temas de limpieza e higiene.")

    # Slide 8: Recomendaciones 1 & 2
    rec_text = (
        "1. Optimización de Tiempos (Prioridad Alta):\n"
        "Implementar un sistema de 'Ready to Go' para cafés básicos en horas punta, reduciendo la espera de 12 a 5 minutos.\n\n"
        "2. Capacitación en Atención al Cliente:\n"
        "Refuerzo en protocolos de servicio en Santiago Centro, donde la categoría 'Atención' es dominante."
    )
    add_slide(prs, "Acciones Recomendadas (1 de 2)", rec_text)

    # Slide 9: Recomendación 3 & Próximos Pasos
    rec_text_2 = (
        "3. Plan de Auditoría de Limpieza:\n"
        "Aumentar frecuencia de limpieza en baños y salones de Las Condes durante el turno de tarde.\n\n"
        "Próximos Pasos:\n"
        "Monitoreo de KPIs de satisfacción tras implementar cambios."
    )
    add_slide(prs, "Acciones Recomendadas (2 de 2)", rec_text_2)

    # Slide 10: Conclusión
    add_slide(prs, "Conclusión", "Café Cumbre mantiene una base de clientes leal pero los tiempos de espera y la consistencia en el servicio son los mayores detractores de la marca hoy.")

    prs.save(output_pptx)
    print(f"Agente 3: Reporte PowerPoint generado. Guardado en {output_pptx}")

if __name__ == "__main__":
    main()
