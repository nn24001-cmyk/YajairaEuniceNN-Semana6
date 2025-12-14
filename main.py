from gestor_notas.py import GestorNotas

# Crear instancia del gestor
gestor=GestorNotas(ruta_txt="notas.txt",ruta_csv="notas.csv",ruta_json="notas.json")

# Leer archivos
gestor.leer_txt()
gestor.leer_csv()
gestor.leer_json()

# Mostrar resumen general
gestor.mostrar_resumen()

# Ejemplo: promedio de una columna del CSV
prom = gestor.promedio_csv("nota")
if prom is not None:
    print(f"\nPromedio de la columna 'nota':{prom}")
