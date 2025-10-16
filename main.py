#  Programa para gestionar lista de compras usando TXT, CSV y JSON
# Incluye lectura, escritura, validaciones y exportaciones.

import json
import csv
from datetime import datetime

# ==========================
#  Leer archivo TXT
# ==========================
def leer_lista_txt(nombre_archivo):
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as f:
            lineas = f.readlines()

        lista = []
        for linea in lineas:
            partes = linea.strip().split("=")
            if len(partes) == 2:
                genero, precio = partes
                try:
                    precio = int(precio.strip())
                    lista.append({"genero": genero.strip(), "precio": precio})
                except ValueError:
                    print(f"  Precio inválido en la línea: {linea.strip()}")
            elif linea.strip() != "":
                print(f"  Línea inválida ignorada: {linea.strip()}")

        return lista

    except FileNotFoundError:
        print(f"  El archivo {nombre_archivo} no existe, se creará uno nuevo.")
        with open(nombre_archivo, "w", encoding="utf-8") as f:
            f.write("")  # crea archivo vacío
        return []


# ==========================
# ✍️ Agregar un nuevo producto/libro
# ==========================
def agregar_producto(nombre_archivo):
    print("\n  Agregar un nuevo producto a la lista")
    genero = input("  Ingresa el nombre del libro o género: ").strip()
    precio_str = input(" Ingresa el precio (solo números): ").strip()

    if not precio_str.isdigit():
        print("  Precio inválido. Debe ser un número.")
        return

    precio = int(precio_str)

    with open(nombre_archivo, "a", encoding="utf-8") as f:
        f.write(f"\n{genero}={precio}")

    print(f" Se agregó: {genero} = {precio}")


# ==========================
#  Generar reportes y archivos (TXT, CSV, JSON)
# ==========================
def generar_archivos(lista):
    if not lista:
        print("  La lista está vacía. Agrega productos primero.")
        return

    total = sum(item["precio"] for item in lista)
    promedio = total / len(lista)
    max_item = max(lista, key=lambda x: x["precio"])
    min_item = min(lista, key=lambda x: x["precio"])

    # 📌 Mostrar resumen en consola
    print("\n Resumen actual:")
    for item in lista:
        print(f"{item['genero']} - ${item['precio']}")
    print(f"\nTotal: ${total:,}")
    print(f"Promedio: ${promedio:,.2f}")
    print(f"Máximo: {max_item['genero']} -> ${max_item['precio']:,}")
    print(f"Mínimo: {min_item['genero']} -> ${min_item['precio']:,}")

    # ==========================
    #  Exportar a TXT
    # ==========================
    with open("resultado_compra.txt", "w", encoding="utf-8") as f:
        f.write(f" Fecha y hora del reporte: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n\n")
        f.write("Resumen de compra:\n")
        f.write("-------------------\n")
        for item in lista:
            f.write(f"{item['genero']} - ${item['precio']}\n")
        f.write("\n")
        f.write(f"Total: ${total}\n")
        f.write(f"Promedio: ${promedio:.2f}\n")
        f.write(f"Máximo: {max_item['genero']} -> ${max_item['precio']}\n")
        f.write(f"Mínimo: {min_item['genero']} -> ${min_item['precio']}\n")

    # ==========================
    #  Exportar a CSV
    # ==========================
    with open("lista.csv", "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["genero", "precio"])
        for item in lista:
            writer.writerow([item["genero"], item["precio"]])

    # ==========================
    #  Exportar a JSON
    # ==========================
    with open("lista.json", "w", encoding="utf-8") as jsonfile:
        json.dump(lista, jsonfile, indent=4, ensure_ascii=False)

    print("\n Archivos generados: resultado_compra.txt, lista.csv, lista.json")


# ==========================
#  Leer desde JSON (opcional)
# ==========================
def leer_desde_json(nombre_archivo_json):
    try:
        with open(nombre_archivo_json, "r", encoding="utf-8") as f:
            datos = json.load(f)
        print("\n Datos leídos desde JSON:")
        for item in datos:
            print(f"{item['genero']} - ${item['precio']}")
    except FileNotFoundError:
        print(f" El archivo {nombre_archivo_json} no existe.")
    except json.JSONDecodeError:
        print(f" El archivo {nombre_archivo_json} está vacío o dañado.")


# ==========================
#  Programa principal con menú
# ==========================
def main():
    nombre_archivo = "lista_compras_proyecto.txt"

    while True:
        print("\n======  MENÚ ======")
        print("1. Ver lista actual y generar archivos")
        print("2. Agregar nuevo producto/libro")
        print("3. Leer desde archivo JSON")
        print("4. Salir")
        option = input("Selecciona una opción (1-4): ").strip()

        if option == '1':
            lista = leer_lista_txt(nombre_archivo)
            generar_archivos(lista)

        elif option == '2':
            agregar_producto(nombre_archivo)
            lista = leer_lista_txt(nombre_archivo)
            generar_archivos(lista)

        elif option == '3':
            leer_desde_json("lista.json")

        elif option == '4':
            print(" Programa finalizado.")
            break

        else:
            print(" Opción no válida, intenta de nuevo.")


if __name__ == "__main__":
    main()
