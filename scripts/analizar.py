import pandas as pd
import json
import os

def main():
    input_file = 'output/reclamos_clasificados.csv'
    output_file = 'output/analisis_patrones.json'
    
    if not os.path.exists(input_file):
        print(f"Error: {input_file} no encontrado. Ejecute el Agente 1 primero.")
        return

    df = pd.read_csv(input_file)
    df['fecha'] = pd.to_datetime(df['fecha'])
    
    # 1. Local con más problemas
    local_counts = df['local'].value_counts().to_dict()
    top_local = df['local'].value_counts().idxmax()
    
    # 2. Categoría dominante por local
    cat_per_local = df.groupby(['local', 'categoria']).size().unstack(fill_value=0)
    top_cat_per_local = cat_per_local.idxmax(axis=1).to_dict()
    
    # 3. Productos que generan más quejas
    top_products = df['producto_mencionado'].value_counts().head(5).to_dict()
    
    # 4. Evolución semanal
    weekly_evolution = df.resample('W', on='fecha').size().to_dict()
    # Convertir keys de datetime a string para JSON
    weekly_evolution = {k.strftime('%Y-%W'): v for k, v in weekly_evolution.items()}
    
    analysis = {
        "resumen_locales": local_counts,
        "local_critico": top_local,
        "categorias_por_local": cat_per_local.to_dict(),
        "dominancia_por_local": top_cat_per_local,
        "productos_criticos": top_products,
        "evolucion_semanal": weekly_evolution,
        "total_reclamos": len(df)
    }
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(analysis, f, indent=4, ensure_ascii=False)
        
    print(f"Agente 2: Análisis de patrones completado. Guardado en {output_file}")

if __name__ == "__main__":
    main()
