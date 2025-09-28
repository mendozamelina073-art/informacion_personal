# ============================================
# Tarea: Trabajando con Diccionarios en Python
# Autor: Mlina Mendoza
# Objetivo: Usar diccionarios para representar información personal y realizar operaciones comunes
# ============================================

# ------------------------------
# Paso 1: Crear un diccionario
# ------------------------------
informacion_personal = {
    "nombre": "Mlina Mendoza",
    "edad": 19,
    "ciudad": "Esmeraldas",
    "profesion": "Estudiante"
}

print("Paso 1 - Diccionario inicial:")
print(informacion_personal)

# ------------------------------
# Paso 2: Acceder y modificar valores (opcional)
# ------------------------------
# La ciudad se mantiene como Esmeraldas
print("\nPaso 2 - Ciudad (sin cambio):")
print(informacion_personal)

# ------------------------------
# Paso 3: Actualizar la profesión
# ------------------------------
informacion_personal["profesion"] = "Ingeniera de Software"

print("\nPaso 3 - Profesión actualizada:")
print(informacion_personal)

# ------------------------------
# Paso 4: Verificar existencia de claves
# ------------------------------
# Agregamos el teléfono si no existe
if "telefono" not in informacion_personal:
    informacion_personal["telefono"] = "0988225589"

print("\nPaso 4 - Agregar teléfono si no existe:")
print(informacion_personal)

# ------------------------------
# Paso 5: Eliminar una clave
# ------------------------------
# Eliminamos la edad porque no es necesaria
informacion_personal.pop("edad", None)

print("\nPaso 5 - Edad eliminada:")
print(informacion_personal)

# ------------------------------
# Paso 6: Imprimir el diccionario final
# ------------------------------
print("\nPaso 6 - Diccionario final:")
print(informacion_personal)

