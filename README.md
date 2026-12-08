# Power BI | Accidentes de tránsito y casos fiscales

Evaluación académica de inteligencia de negocios y modelado dimensional.

## Modelo
El Excel de origen contiene 15 hojas: 2 tablas de hechos (900 filas cada una) y 13 dimensiones. El modelo de Power BI incluye 14 relaciones y 11 medidas DAX.

- Accidentes: fallecidos, heridos, vehículos y severidad.
- Casos fiscales: tipificación, fiscalía y comisaría.
- Dimensiones geográficas, temporales, causas, clima, vehículos y factores viales.

## Evidencias
- `modelo.md`: estructura, relaciones y medidas seleccionadas.
- `generar_demo.py`: genera un Excel completamente ficticio con las 15 hojas y las columnas de origen para practicar la reconstrucción del modelo.
- `requirements.txt`: dependencia del generador.

## Reproducción
```bash
python -m pip install -r requirements.txt
python generar_demo.py
```
Importar `DW_Accidentes_demo.xlsx` en Power BI Desktop y configurar las relaciones y medidas descritas en el modelo. Esta demostración no incluye el informe PBIX/PBIT original ni datos de expedientes reales. No se ha validado el refresco en Power BI Desktop. Las medidas de gravedad y mortalidad requieren interpretación cuidadosa.

## Autor
Gonzalo Correa Arenas — evaluación académica.
