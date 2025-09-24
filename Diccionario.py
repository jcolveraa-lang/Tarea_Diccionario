# 1. Crear un Diccionario
informacion_personal = {
    "nombre": "Jose Sanchez",
    "edad": 23,
    "ciudad": "Quito",
    "profesion": "Mecanico"
}

# 2. Acceder y Modificar Valores
informacion_personal["ciudad"] = "Guayaquil"   # Modifico la ciudad
informacion_personal["hobby"] = "Leer"         # Agrego un nuevo dato

# 3. Verificar Existencia de Claves
if "telefono" not in informacion_personal:
    informacion_personal["telefono"] = "0932994958"  # Número ficticio

# 4. Eliminar una Clave
del informacion_personal["edad"]

# 5. Imprimir Diccionario Final
print(informacion_personal)