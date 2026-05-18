# Ecosistema de Agentes - Café Cumbre

Este proyecto utiliza una arquitectura descentralizada de Agentes de Inteligencia Artificial ("Agentificada"). La lógica operativa está gobernada por instrucciones naturales y definiciones de Personas y Habilidades (Skills) que cualquier CLI o Agente de IA puede interpretar y ejecutar.

## Topología de Agentes

El sistema se compone de tres agentes principales que actúan de manera secuencial:

### 1. Agente Clasificador
- **Ubicación:** `agents/clasificador/AGENTS.md`
- **Rol:** Especialista en Procesamiento de Lenguaje Natural (NLP).
- **Habilidades (Skills):**
  - `taxonomia/SKILL.md`: Reglas para categorizar el texto.
  - `urgencia/SKILL.md`: Criterios para determinar criticidad y sentimiento.

### 2. Agente Analista
- **Ubicación:** `agents/analista/AGENTS.md`
- **Rol:** Científico de Datos Operativos.
- **Habilidades (Skills):**
  - `analisis/SKILL.md`: Definición de métricas, cortes y cálculos estadísticos.
  - `visualizacion/SKILL.md`: Estándares de la paleta corporativa y tipos de gráficos permitidos.

### 3. Agente Reportero
- **Ubicación:** `agents/reportero/AGENTS.md`
- **Rol:** Consultor de Estrategia y Comunicación.
- **Habilidades (Skills):**
  - `presentacion/SKILL.md`: Estructura narrativa del deck de 10 diapositivas.
  - `redaccion/SKILL.md`: Tono ejecutivo y forma de estructurar recomendaciones.

---

## Instrucciones de Orquestación

Para ejecutar el flujo de trabajo completo de la gestión de reclamos, tu CLI de IA debe orquestar e invocar a los subagentes secuencialmente, utilizando los siguientes prompts:

### Paso 1: Clasificación de Reclamos
> "Actúa como el Agente Clasificador definido en `agents/clasificador/AGENTS.md`. Tu objetivo es ejecutar la clasificación de reclamos leyendo tus habilidades y usando el script `scripts/clasificar.py`. Asegúrate de que el resultado quede en `output/reclamos_clasificados.csv`."

### Paso 2: Análisis de Patrones
> "Actúa como el Agente Analista definido en `agents/analista/AGENTS.md`. Tu objetivo es analizar los reclamos clasificados, generar el JSON de inteligencia y los gráficos en `output/graficos/` usando el script `scripts/analizar.py`."

### Paso 3: Generación de Reporte Ejecutivo
> "Actúa como el Agente Reportero definido en `agents/reportero/AGENTS.md`. Tu objetivo es sintetizar los hallazgos y generar la presentación PowerPoint `output/reporte_semanal.pptx` usando el script `scripts/generar_reporte.py`."
