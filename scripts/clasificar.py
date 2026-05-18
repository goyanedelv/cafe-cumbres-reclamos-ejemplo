import pandas as pd
import os

def classify_complaint(text):
    text = text.lower()
    
    # Categoría
    category = "Otros"
    if any(word in text for word in ["espera", "minuto", "tardo", "lento", "demora"]):
        category = "Tiempo de espera"
    elif any(word in text for word in ["frio", "sabor", "malo", "quemado", "pelo", "calidad", "crudo"]):
        category = "Calidad del producto"
    elif any(word in text for word in ["atencion", "trato", "pesado", "grosero", "amabilidad", "servicio"]):
        category = "Atención al cliente"
    elif any(word in text for word in ["sucio", "limpieza", "baño", "piso", "mesa", "mugre"]):
        category = "Limpieza"
    elif any(word in text for word in ["equivoco", "pedido", "falta", "otro producto", "cambiaron"]):
        category = "Error en pedido"
    elif any(word in text for word in ["precio", "caro", "cobro", "estafa", "dinero", "valor"]):
        category = "Precio"
        
    # Sentimiento
    sentiment = "Neutral"
    if any(word in text for word in ["pesimo", "horrible", "asco", "malo", "nunca mas"]):
        sentiment = "Negativo"
    elif any(word in text for word in ["bueno", "pero", "ok", "mejorar"]):
        sentiment = "Neutral" # La mayoría de reclamos son negativos por definición
    else:
        sentiment = "Negativo"
        
    # Urgencia
    urgency = "Media"
    if any(word in text for word in ["urgente", "pelo", "sucio", "asco", "intolerante", "alergia"]):
        urgency = "Alta"
    elif any(word in text for word in ["espera", "precio"]):
        urgency = "Baja"
        
    return category, urgency, sentiment

def main():
    input_file = 'data/reclamos_cafe_cumbre.csv'
    output_file = 'output/reclamos_clasificados.csv'
    
    if not os.path.exists('output'):
        os.makedirs('output')
        
    df = pd.read_csv(input_file)
    
    classifications = df['reclamo'].apply(classify_complaint)
    df[['categoria', 'urgencia', 'sentimiento']] = pd.DataFrame(classifications.tolist(), index=df.index)
    
    df.to_csv(output_file, index=False)
    print(f"Agente 1: Clasificación completada. Guardado en {output_file}")

if __name__ == "__main__":
    main()
