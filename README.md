## Diferencia entre write() y append()

- write() (modo "w"):
  - Crea el archivo si no existe.
  - Sobrescribe todo el contenido si ya existe.

- append() (modo "a"):
  - Crea el archivo si no existe.
  - Agrega contenido al final sin borrar lo anterior.

En resumen:
- "w" reemplaza contenido
- "a" añade contenido


## Ventaja de usar with open(...)

- Cierra el archivo automáticamente.
- Evita errores si ocurre una excepción.
- Hace el código más limpio y fácil de leer.

### Ejemplo

```python
with open("datos.txt", "r") as archivo:
    print(archivo.read())