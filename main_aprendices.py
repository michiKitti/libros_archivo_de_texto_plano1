# main.py
# Directorio de Aprendices (CRUD) - usa TXT, CSV y JSON
# Usa open(), read(), readiness(), with open(...) as, write(), json.dump/json.load

import os
import csv
import json
from datetime import datetime

ARCH_TXT = "aprendices.txt"
ARCH_CSV = "aprendices.csv"
ARCH_JSON = "aprendices.json"

# ---------- UTILIDADES DE ARCHIVO ----------
def asegurar_archivo(nombre):
    """Crea archivo vacío si no existe"""
    if not os.path.exists(nombre):
        with open(nombre, "w", encoding="utf-8") as f:
            f.write("")  # archivo vacío

# ---------- LEER TXT (open, readiness, read) ----------
def leer_aprendices_txt(nombre):
    """Lee aprendices desde un archivo TXT (documento, nombre, edad por línea).
       Devuelve lista de dicts: [{'documento':..., 'nombre':..., 'edad':...}, ...]"""
    asegurar_archivo(nombre)
    lista = []
    # ejemplo de uso de read() para obtener el contenido crudo
    with open(nombre, "r", encoding="utf-8") as f:
        f.read()
    # (opcional) mostrar contenido crudo: print(contenido_crudo)

    # ahora usamos readiness() para procesar línea por línea
    with open(nombre, "r", encoding="utf-8") as f:
        lineas = f.readlines()

    for linea in lineas:
        linea = linea.strip()
        if not linea:
            continue
        partes = linea.split(",")
        if len(partes) >= 3:
            documento = partes[0].strip()
            nombre_p = partes[1].strip()
            # unir el resto por si el nombre contuviera comas (poco probable)
            edad_str = partes[2].strip()
            try:
                edad = int(edad_str)
            except ValueError:
                print(f"  Edad inválida, línea ignorada: {linea}")
                continue
            lista.append({"documento": documento, "nombre": nombre_p, "edad": edad})
        else:
            print(f" Línea inválida ignorada (formato): {linea}")
    return lista

# ---------- GUARDAR TXT (sobrescribir) ----------
def guardar_aprendices_txt(lista, nombre):
    """Sobrescribe el archivo TXT con la lista dada"""
    with open(nombre, "w", encoding="utf-8") as f:
        for item in lista:
            f.write(f"{item['documento']},{item['nombre']},{item['edad']}\n")

# ---------- EXPORTAR CSV ----------
def exportar_csv(lista, nombre_csv=ARCH_CSV):
    with open(nombre_csv, "w", newline="", encoding="utf-8") as f:
        campos = ["documento", "nombre", "edad"]
        writer = csv.DictWriter(f, fieldnames=campos)
        writer.writeheader()
        writer.writerows(lista)

# ---------- EXPORTAR JSON (json.dump) ----------
def exportar_json(lista, nombre_json=ARCH_JSON):
    with open(nombre_json, "w", encoding="utf-8") as f:
        json.dump(lista, f, ensure_ascii=False, indent=4)

# ---------- LEER JSON (json.load) ----------
def leer_json(nombre_json=ARCH_JSON):
    try:
        with open(nombre_json, "r", encoding="utf-8") as f:
            datos = json.load(f)
        return datos
    except FileNotFoundError:
        print(f" No existe {nombre_json}")
        return []
    except json.JSONDecodeError:
        print(f" {nombre_json} está vacío o con formato inválido")
        return []

# ---------- CRUD ----------
def crear_aprendiz(nombre_archivo):
    documento = input("Documento (ID): ").strip()
    if not documento:
        print(" Documento obligatorio.")
        return
    # evitar duplicados
    lista = leer_aprendices_txt(nombre_archivo)
    if any(a["documento"] == documento for a in lista):
        print(" Ya existe un aprendiz con ese documento.")
        return
    nombre = input("Nombre completo: ").strip()
    edad_str = input("Edad: ").strip()
    if not edad_str.isdigit():
        print(" Edad inválida.")
        return
    edad = int(edad_str)
    # append al archivo con with open (modo append)
    with open(nombre_archivo, "a", encoding="utf-8") as f:
        f.write(f"{documento},{nombre},{edad}\n")
    print("Aprendiz creado.")

def listar_aprendices(nombre_archivo):
    lista = leer_aprendices_txt(nombre_archivo)
    if not lista:
        print(" No hay aprendices registrados.")
        return
    print("\n Lista de aprendices:")
    for a in lista:
        print(f"- Documento: {a['documento']} | Nombre: {a['nombre']} | Edad: {a['edad']}")

def actualizar_aprendiz(nombre_archivo):
    doc = input("Documento del aprendiz a actualizar: ").strip()
    lista = leer_aprendices_txt(nombre_archivo)
    encontrado = False
    for item in lista:
        if item["documento"] == doc:
            encontrado = True
            print(f"Encontrado: {item['nombre']} ({item['edad']} años)")
            nuevo_nombre = input("Nuevo nombre (Enter para mantener): ").strip()
            nueva_edad = input("Nueva edad (Enter para mantener): ").strip()
            if nuevo_nombre:
                item["nombre"] = nuevo_nombre
            if nueva_edad:
                if nueva_edad.isdigit():
                    item["edad"] = int(nueva_edad)
                else:
                    print(" Edad inválida, se mantiene la anterior.")
            break
    if not encontrado:
        print(" Aprendiz no encontrado.")
        return
    guardar_aprendices_txt(lista, nombre_archivo)
    # actualizar también CSV y JSON automáticamente
    exportar_csv(lista)
    exportar_json(lista)
    print(" Aprendiz actualizado y archivos exportados.")

def eliminar_aprendiz(nombre_archivo):
    doc = input("Documento del aprendiz a eliminar: ").strip()
    lista = leer_aprendices_txt(nombre_archivo)
    nueva_lista = [a for a in lista if a["documento"] != doc]
    if len(nueva_lista) == len(lista):
        print(" Aprendiz no encontrado.")
        return
    guardar_aprendices_txt(nueva_lista, nombre_archivo)
    exportar_csv(nueva_lista)
    exportar_json(nueva_lista)
    print(" Aprendiz eliminado y archivos actualizados.")

# ---------- Generar reportes y log ----------
def generar_reportes(nombre_archivo):
    lista = leer_aprendices_txt(nombre_archivo)
    if not lista:
        print(" Lista vacía; nada que exportar.")
        return
    exportar_csv(lista)
    exportar_json(lista)
    # crear un archivo de registro con fecha y hora
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    nombre_log = f"registro_aprendices_{ts}.txt"
    with open(nombre_log, "w", encoding="utf-8") as f:
        f.write(f"Reporte generado: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")
        f.write("Contenido actual del archivo TXT (raw):\n\n")
        # incluir raw con read()
        with open(nombre_archivo, "r", encoding="utf-8") as orig:
            raw = orig.read()
        f.write(raw + "\n")
        f.write("\nResumen en JSON:\n")
        json.dump(lista, f, ensure_ascii=False, indent=4)
    print(f" Reportes generados: {ARCH_CSV}, {ARCH_JSON}, y log {nombre_log}")

# ---------- MENU PRINCIPAL ----------
def main():
    asegurar_archivo(ARCH_TXT)  # asegura que exista el archivo
    while True:
        print("\n===== DIRECTORIO DE APRENDICES (CRUD) =====")
        print("1) Crear aprendiz")
        print("2) Listar aprendices")
        print("3) Actualizar aprendiz")
        print("4) Eliminar aprendiz")
        print("5) Exportar / Generar reportes (CSV + JSON + log)")
        print("6) Leer desde archivo JSON (mostrar)")
        print("7) Salir")
        option = input("Selecciona opción (1-7): ").strip()
        if option == "1":
            crear_aprendiz(ARCH_TXT)
        elif option == "2":
            listar_aprendices(ARCH_TXT)
        elif option == "3":
            actualizar_aprendiz(ARCH_TXT)
        elif option == "4":
            eliminar_aprendiz(ARCH_TXT)
        elif option == "5":
            generar_reportes(ARCH_TXT)
        elif option == "6":
            datos = leer_json(ARCH_JSON)
            if datos:
                print("\n Datos desde JSON:")
                for d in datos:
                    print(f"- {d['documento']} | {d['nombre']} | {d['edad']}")
        elif option == "7":
            print(" Saliendo. ¡Hasta luego!")
            break
        else:
            print("️ Opción no válida, intenta de nuevo.")

if __name__ == "__main__":
    main()
