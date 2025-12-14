import csv
import json

class GestorNotas:

    def __init__(self, ruta_txt=None, ruta_csv=None, ruta_json=None):
        self.ruta_txt=ruta_txt
        self.ruta_csv=ruta_csv
        self.ruta_json=ruta_json

        self.datos_txt=[]
        self.datos_csv=[]
        self.datos_json=[]

#Métodos para archivos.txt

    def leer_txt(self):
        if not self.ruta_txt:
            print("No hay ruta TXT asignada.")
            return

        try:
            with open(self.ruta_txt, "r", encoding="utf-8") as file:
                self.datos_txt=[linea.strip() for linea in file.readlines()]
            print("Archivo TXT leído correctamente.")
        except FileNotFoundError:
            print("Error: No se encontró el archivo TXT.")
            
#Métodos para archivos.csv

    def leer_csv(self):
        if not self.ruta_csv:
            print("No hay ruta CSV asignada.")
            return

        try:
            with open(self.ruta_csv, "r", encoding="utf-8") as f:
                lector=csv.DictReader(f)
                self.datos_csv=list(lector)
            print("Archivo CSV leído correctamente.")
        except FileNotFoundError:
            print("Error: No se encontró el archivo CSV.")

    def promedio_csv(self, columna):
        if not self.datos_csv:
            print("Primero cargá el CSV con leer_csv()")
            return None

        try:
            valores=[float(fila[columna]) for fila in self.datos_csv]
            return sum(valores)/len(valores)
        except KeyError:
            print(f"Error: La columna '{columna}' no existe.")
        except ValueError:
            print("Error: La columna contiene datos no numéricos.")

#Métodos para archivos.json

    def leer_json(self):
        if not self.ruta_json:
            print("No hay ruta JSON asignada.")
            return

        try:
            with open(self.ruta_json, "r", encoding="utf-8") as f:
                self.datos_json=json.load(f)
            print("Archivo JSON leído correctamente.")
        except FileNotFoundError:
            print("Error: No se encontró el archivo JSON.")
        except json.JSONDecodeError:
            print("Error: El JSON está mal formado.")

#Método general

    def mostrar_resumen(self):
        """Imprime un resumen general de lo cargado."""
        print("\n======= Resumen =======")
        print(f"TXT: {len(self.datos_txt)} líneas cargadas")
        print(f"CSV: {len(self.datos_csv)} registros cargados")
        print(f"JSON: {len(self.datos_json)} elementos cargados")
