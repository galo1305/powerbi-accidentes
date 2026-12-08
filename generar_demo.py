"""Generate a fully fictional workbook using the academic source schema, not source rows."""
import random
from datetime import date, timedelta, time
from openpyxl import Workbook

def main():
    rng = random.Random(42)
    wb = Workbook()
    wb.remove(wb.active)
    def sheet(name, headers, rows):
        ws = wb.create_sheet(name)
        ws.append(headers.split("|"))
        for row in rows:
            ws.append(list(row))
        ws.freeze_panes = "A2"
    accidents, fiscal, dates = [], [], []
    months = ["enero","febrero","marzo","abril","mayo","junio","julio","agosto","septiembre","octubre","noviembre","diciembre"]
    weekdays = ["lunes","martes","miércoles","jueves","viernes","sábado","domingo"]
    for i in range(1,121):
        d = date(2025,1,1) + timedelta(days=rng.randrange(600))
        hour = rng.randrange(24)
        district = rng.randrange(1,7)
        dead = rng.choices([0,1,2],[85,13,2])[0]
        injured = rng.randrange(5)
        dates.append([i,d,time(hour),d.year,d.month,months[d.month-1],(d.month-1)//3+1,d.day,weekdays[d.weekday()],d.weekday()>=5,"Día" if 6<=hour<18 else "Noche"])
        accidents.append([i,f"DEMO-{i:04d}",district,i,rng.randrange(1,4),rng.randrange(1,4),rng.randrange(1,4),rng.randrange(1,3),rng.randrange(1,4),dead,injured,rng.randrange(1,4),3*dead+injured])
        fiscal.append([i,i,district,district,rng.randrange(1,3),f"FICTICIO-P-{i:04d}",f"FICTICIO-F-{i:04d}",1])
    sheet("FACT_Accidentes","ID_Accidente|ID_Accidente_Origen|ID_Distrito|ID_Tiempo|ID_TipoAccidente|ID_Vehiculo|ID_Causa|ID_Clima|ID_Via|Cant_Fallecidos|Cant_Heridos|Cant_Vehiculos|Severidad_Score",accidents)
    sheet("DIM_Departamento","ID_Departamento|Nombre_Departamento",[(i,f"Departamento demo {i}") for i in range(1,4)])
    sheet("DIM_Provincia","ID_Provincia|Nombre_Provincia|ID_Departamento",[(i,f"Provincia demo {i}",(i-1)//2+1) for i in range(1,7)])
    sheet("DIM_Distrito","ID_Distrito|Nombre_Distrito|ID_Provincia",[(i,f"Distrito demo {i}",i) for i in range(1,7)])
    sheet("DIM_Tiempo","ID_Tiempo|Fecha|Hora|Año|Mes|Nombre_Mes|Trimestre|Día|Dia_Semana|Es_FinDeSemana|Franja_Horaria",dates)
    sheet("DIM_TipoAccidente","ID_TipoAccidente|Categoria",[(1,"Choque"),(2,"Atropello"),(3,"Despiste")])
    sheet("DIM_Vehiculo","ID_Vehiculo|Tipo_Vehiculo|Uso",[(1,"Auto","Particular"),(2,"Bus","Público"),(3,"Moto","Particular")])
    sheet("DIM_Causa","ID_Causa|Descripción_Causa",[(1,"Distracción"),(2,"Exceso de velocidad"),(3,"No determinado")])
    sheet("DIM_Clima","ID_Clima|Estado_Climático",[(1,"Despejado"),(2,"Lluvia")])
    sheet("DIM_FactoresVia","ID_Via|Tipo_Vía|Estado_Vía|Iluminación",[(1,"Urbana","Buena","Adecuada"),(2,"Carretera","Regular","Limitada"),(3,"Urbana","Regular","Adecuada")])
    sheet("FACT_Fiscalia","ID_Caso_Fiscal|ID_Accidente|ID_Fiscalia|ID_Comisaria|ID_Tipificacion|Nro_Expediente_Policial|Nro_Carpeta_Fiscal|Cant_Casos",fiscal)
    sheet("DIM_Distrito_Fiscal","ID_Distrito_Fiscal|Distrito_Fiscal",[(i,f"Distrito fiscal demo {i}") for i in range(1,4)])
    sheet("DIM_Fiscalia","ID_Fiscalia|Fiscalia_Competente|ID_Distrito_Fiscal",[(i,f"Fiscalía demo {i}",(i-1)//2+1) for i in range(1,7)])
    sheet("DIM_Comisaria","ID_Comisaria|Comisaria_Jurisdiccional|Jurisdiccion_Distrito_Fiscal",[(i,f"Comisaría demo {i}",f"Distrito fiscal demo {(i-1)//2+1}") for i in range(1,7)])
    sheet("DIM_Tipificacion","ID_Tipificacion|Tipificacion_Penal",[(1,"Categoría ficticia A"),(2,"Categoría ficticia B")])
    wb.save("DW_Accidentes_demo.xlsx")
    print("Generated DW_Accidentes_demo.xlsx (15 sheets, fictional data only)")

if __name__ == "__main__":
    main()
