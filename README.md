# Procesamiento de Reclamos - Café Cumbre

> **Nota:** Este proyecto es un "Ejemplo de juguete" (toy project) diseñado exclusivamente para ilustrar la **agentificación de un proceso**. Demuestra cómo transformar un flujo de trabajo tradicional en una arquitectura modular operada por múltiples Agentes de IA.

Este proyecto implementa una solución automatizada para el análisis de reclamos de clientes de la cadena "Café Cumbre" en Santiago. Utiliza una arquitectura modular de 3 agentes que operan de forma secuencial.

## Estructura del Proyecto

- `data/`: Contiene el archivo fuente `reclamos_cafe_cumbre.csv`.
- `agents/`: Contiene el conocimiento, persona y habilidades (skills) de los 3 agentes (Clasificador, Analista, Reportero).
- `scripts/`: Código fuente (`clasificar.py`, `analizar.py`, `generar_reporte.py`) ejecutado por los agentes.
- `output/`: Directorio donde se guardan los entregables (CSV, JSON, gráficos y PPTX).
- `AGENTS.md`: Documentación detallada de la orquestación, los roles y las interacciones del ecosistema.

## Requisitos

El sistema requiere Python 3.10+ y las siguientes librerías:
- `pandas`
- `python-pptx`
- `matplotlib`
- `seaborn`

## Cómo ejecutar (Vía CLI de IA)

Este proyecto está diseñado para ser operado directamente desde un agente de IA en la línea de comandos (CLI). El sistema orquesta a los agentes de forma autónoma.

### Opción 1: Flujo Completo (Recomendado)
Pídele a tu IA que ejecute el flujo de trabajo completo definido en la orquestación principal:
> "Ejecuta el flujo completo de reclamos de Café Cumbre siguiendo los pasos de orquestación en AGENTS.md"

### Opción 2: Invocación por Agente
Puedes invocar a un agente específico para una tarea puntual:

1. **Clasificar:** "Actúa como el Agente Clasificador definido en `agents/clasificador/AGENTS.md` y procesa los reclamos crudos."
2. **Analizar:** "Actúa como el Agente Analista definido en `agents/analista/AGENTS.md` para descubrir patrones en los datos clasificados."
3. **Reportar:** "Actúa como el Agente Reportero definido en `agents/reportero/AGENTS.md` y genera la presentación PowerPoint final."

## Estructura de Conocimiento
Los agentes no solo ejecutan código, sino que consultan su propia base de conocimiento antes de actuar:
- **Agentes (`AGENTS.md`)**: Definen la "Persona", misión y reglas de invocación en sus respectivos directorios.
- **Habilidades (`SKILL.md`)**: Contienen la taxonomía, reglas de negocio y estándares visuales.

## Configuración Visual
Los gráficos utilizan la paleta de colores corporativa:
- Rojo: `#C0504D`
- Azul: `#2B579A`
- Verde: `#0B7A4E`
