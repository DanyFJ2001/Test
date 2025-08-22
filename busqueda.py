def busqueda_lineal(arr, objetivo):
    for i in range(len(arr)):
        if arr[i] == objetivo:
            return i
    return -1

def busqueda_binaria_iterativa(arr, objetivo):
    izq, der = 0, len(arr) - 1
    while izq <= der:
        mit = (izq + der) // 2
        if arr[mit] == objetivo:
            return mit
        elif arr[mit] < objetivo:
            izq = mit + 1
        else:
            der = mit - 1
    return -1

def busqueda_binaria_recursiva(arr, objetivo, izq=0, der=None):
    if der is None:
        der = len(arr) - 1
    if izq > der:
        return -1
    mit = (izq + der) // 2
    if arr[mit] == objetivo:
        return mit
    elif arr[mit] < objetivo:
        return busqueda_binaria_recursiva(arr, objetivo, mit + 1, der)
    else:
        return busqueda_binaria_recursiva(arr, objetivo, izq, mit - 1)

# CASOS DESTRUCTIVOS BÚSQUEDA LINEAL
def test_busqueda_lineal_error_none():
    busqueda_lineal(None, 9)

def test_busqueda_lineal_error_tipo_entero():
    busqueda_lineal(123, 9)

def test_busqueda_lineal_error_diccionario():
    busqueda_lineal({"a": 1}, 9)

# CASOS DESTRUCTIVOS BÚSQUEDA BINARIA ITERATIVA
def test_binaria_iterativa_error_array_desordenado():
    busqueda_binaria_iterativa([5, 2, 8, 1], 5)

def test_binaria_iterativa_error_none():
    busqueda_binaria_iterativa(None, 5)

def test_binaria_iterativa_error_string():
    busqueda_binaria_iterativa("texto", 5)

# CASOS DESTRUCTIVOS BÚSQUEDA BINARIA RECURSIVA
def test_binaria_recursiva_error_array_desordenado():
    busqueda_binaria_recursiva([9, 1, 5, 3], 5)

def test_binaria_recursiva_error_none():
    busqueda_binaria_recursiva(None, 5)

def test_binaria_recursiva_error_tipo_float():
    busqueda_binaria_recursiva(3.14, 5)