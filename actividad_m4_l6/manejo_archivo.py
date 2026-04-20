# manejo_archivos.py

# 1. Escribir en un archivo
archivo = open("datos.txt", "w")
archivo.write("Primera linea de texto\n")
archivo.write("Segunda linea de texto\n")
archivo.write("Tercera linea de texto\n")
archivo.write("Cuarta linea de texto\n")
archivo.close()

print("Archivo creado y datos escritos.\n")


# 2. Leer el archivo completo
archivo = open("datos.txt", "r")
contenido = archivo.read()
print("Contenido completo del archivo:")
print(contenido)
archivo.close()


# 3. Leer línea por línea
archivo = open("datos.txt", "r")

print("Primera linea usando readline():")
print(archivo.readline())

print("Resto del archivo linea por linea:")
for linea in archivo:
    print(linea.strip())

archivo.close()


# 4. Añadir contenido (modo append)
archivo = open("datos.txt", "a")
archivo.write("Quinta linea agregada\n")
archivo.close()

print("\nLinea agregada correctamente.\n")

# Verificar contenido actualizado
archivo = open("datos.txt", "r")
print("Contenido actualizado:")
print(archivo.read())
archivo.close()


# 5. Atributos y cierre
archivo = open("datos.txt", "r")

print("Atributos del archivo:")
print("Nombre:", archivo.name)
print("Modo:", archivo.mode)
print("¿Está cerrado?:", archivo.closed)

archivo.close()

print("¿Está cerrado después de close()?:", archivo.closed)

















