# Modelo dimensional

La fuente académica original tiene 900 filas en FACT_Accidentes y 900 en FACT_Fiscalia. La demostración generada contiene 120 accidentes ficticios y 120 casos ficticios.

## Relaciones del modelo original
Cada fila indica columna foránea → clave de destino. Configurar cardinalidad muchos a uno y filtrado de dimensión a hecho, salvo la relación entre hechos, que en la plantilla original es uno a uno y bidireccional. Validar cardinalidades y propagación de filtros antes de usar el informe.

| Origen | Destino | Clave |
|---|---|---|
| FACT_Accidentes | DIM_Causa | ID_Causa |
| FACT_Accidentes | DIM_Clima | ID_Clima |
| FACT_Fiscalia | DIM_Comisaria | ID_Comisaria |
| DIM_Provincia | DIM_Departamento | ID_Departamento |
| FACT_Accidentes | DIM_Distrito | ID_Distrito |
| DIM_Distrito | DIM_Provincia | ID_Provincia |
| DIM_Fiscalia | DIM_Distrito_Fiscal | ID_Distrito_Fiscal |
| FACT_Accidentes | DIM_FactoresVia | ID_Via |
| FACT_Fiscalia | DIM_Fiscalia | ID_Fiscalia |
| FACT_Accidentes | DIM_Tiempo | ID_Tiempo |
| FACT_Fiscalia | DIM_Tipificacion | ID_Tipificacion |
| FACT_Accidentes | DIM_Vehiculo | ID_Vehiculo |
| FACT_Accidentes | DIM_TipoAccidente | ID_TipoAccidente |
| FACT_Fiscalia | FACT_Accidentes | ID_Accidente |

## Medidas DAX del ejercicio (selección)

```dax
Total accidentes = COUNT(FACT_Accidentes[ID_Accidente])
Total fallecidos = SUM(FACT_Accidentes[Cant_Fallecidos])
Total heridos = SUM(FACT_Accidentes[Cant_Heridos])
Severidad promedio = AVERAGE(FACT_Accidentes[Severidad_Score])
Indice de mortalidad = DIVIDE(SUM(FACT_Accidentes[Cant_Fallecidos]),COUNT(FACT_Accidentes[ID_Accidente]),0)
Total casos fiscales = COUNT(FACT_Fiscalia[ID_Caso_Fiscal])
Puntaje_Gravedad = SUM(FACT_Accidentes[Cant_Fallecidos])*3+SUM(FACT_Accidentes[Cant_Heridos])*1+SUM(FACT_Fiscalia[Cant_Casos])*2
Ranking_Departamentos = RANKX(ALL(DIM_Departamento[Nombre_Departamento]),[Puntaje_Gravedad],,DESC,Dense)
```

Las otras medidas originales cubren porcentaje de accidentes graves, participación por tipificación y variación anual de casos. El denominador del porcentaje de accidentes graves requiere revisión; el índice de mortalidad original expresa fallecidos por accidente, no un porcentaje de personas.

## Visualización recomendada
Tarjetas de accidentes, fallecidos, heridos y casos fiscales; evolución mensual, distribución por causa, ranking territorial y filtros por fecha y geografía. La demostración es ficticia y no representa estadísticas oficiales.
