# 📚 Programa para gestionar lista de compras desde un archivo de texto.
# Permite leer la lista, generar reportes, exportar a CSV y JSON, y agregar nuevos productos.

import pandas as pd
from datetime import datetime   # 👈 Import para manejar fecha y hora

# ==========================
# 📄 Leer archivo TXT y convertirlo en DataFrame
# ==========================
def leer_lista_txt(nombre_archivo):
    try:
        df = pd.read_csv(nombre_archivo, sep='=', header=None, names=['genero', 'precio'], encoding='utf-8')
        df['genero'] = df['genero'].astype(str).str.strip()
        df['precio'] = pd.to_numeric(df['precio'], errors='coerce').fillna(0).astype(int)
        return df
    except FileNotFoundError:
        print(f"⚠️ El archivo {nombre_archivo} no existe, se creará uno nuevo.")
        with open(nombre_archivo, 'w', encoding='utf-8') as f:
            f.write("")  # crear archivo vacío
        return pd.DataFrame(columns=['genero', 'precio'])

# ==========================
# ✍️ Agregar un nuevo producto/libro
# ==========================
def agregar_producto(nombre_archivo):
    print("\n📝 Agregar un nuevo producto a la lista")
    genero = input("👉 Ingresa el nombre del libro o género: ").strip()
    precio_str = input("👉 Ingresa el precio (solo números): ").strip()

    # Validar que el precio sea número
    if not precio_str.isdigit():
        print("⚠️ Precio inválido. Debe ser un número.")
        return

    precio = int(precio_str)

    # Agregar la línea al archivo TXT
    with open(nombre_archivo, 'a', encoding='utf-8') as f:
        f.write(f"\n{genero}={precio}")

    print(f"✅ Se agregó: {genero} = {precio}")

# ==========================
# 🧮 Generar reportes y archivos (CSV, JSON, TXT)
# ==========================
def generar_archivos(df):
    if df.empty:
        print("⚠️ La lista está vacía. Agrega productos primero.")
        return

    # Estadísticas básicas
    total = int(df['precio'].sum())
    promedio = float(df['precio'].mean())
    max_row = df.loc[df['precio'].idxmax()]
    min_row = df.loc[df['precio'].idxmin()]

    # Mostrar resumen en consola
    print("\n📊 Resumen de la lista actual:")
    print(df)
    print(f"\nTotal: ${total:,}")
    print(f"Promedio: ${promedio:,.2f}")
    print(f"Máximo: {max_row['genero']} -> ${max_row['precio']:,}")
    print(f"Mínimo: {min_row['genero']} -> ${min_row['precio']:,}")

    # Exportar CSV, JSON y ordenado
    df.to_csv("lista.csv", index=False, encoding='utf-8')
    df.to_json("lista.json", orient='records', force_ascii=False)
    df.sort_values(by='precio', ascending=False).to_csv("lista_ordenada.csv", index=False, encoding='utf-8')

    # Crear TXT de resumen
    with open("resultado_compra.txt", "w", encoding="utf-8") as f:
        # 👇 Agregamos la fecha y hora actual aquí
        f.write(f"📅 Fecha y hora del reporte: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n\n")

        f.write("Resumen de compra:\n")
        f.write("-------------------\n")
        for _, row in df.iterrows():
            f.write(f"{row['genero']} - ${int(row['precio'])}\n")
        f.write("\n")
        f.write(f"Total: ${total}\n")
        f.write(f"Promedio: ${promedio:.2f}\n")
        f.write(f"Máximo: {max_row['genero']} -> ${max_row['precio']}\n")
        f.write(f"Mínimo: {min_row['genero']} -> ${min_row['precio']}\n")

    print("\n✅ Archivos generados: lista.csv, lista.json, lista_ordenada.csv, resultado_compra.txt")

# ==========================
# 🧭 Programa principal con menú
# ==========================
def main():
    nombre_archivo = "lista_compras_proyecto.txt"

    while True:
        print("\n====== 📚 MENÚ ======")
        print("1. Ver lista actual y generar archivos")
        print("2. Agregar nuevo producto/libro")
        print("3. Salir")
        option = input("Selecciona una opción (1-3): ").strip()

        if option == '1':
            df = leer_lista_txt(nombre_archivo)
            generar_archivos(df)

        elif option == '2':
            agregar_producto(nombre_archivo)
            df = leer_lista_txt(nombre_archivo)
            generar_archivos(df)

        elif option == '3':
            print("👋 Programa finalizado.")
            break

        else:
            print("⚠️ Opción no válida, intenta de nuevo.")

if __name__ == "__main__":
    main()

