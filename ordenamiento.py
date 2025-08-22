
def ordenamiento_burbuja(arr):
    n=len(arr)
    operaciones=0
    print(arr)
    for i in range(n):
        for j in range(0,n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
                operaciones+=1
            operaciones+=1
            print(arr)
    print(f"Numero de operaciones en ordenamiento burbuja: {operaciones}")
    return arr

def ordenamiento_seleccion(arr):
    n=len(arr)
    operaciones=0
    print(arr)
    for i in range(n):
        min_idx=i
        for j in range(i+1,n):
            if arr[min_idx]>arr[j]:
                min_idx=j
                operaciones+=1
            arr[i],arr[min_idx]=arr[min_idx],arr[i]
            operaciones+=1
            print(arr)
    print(f"Numero de operaciones en ordenamiento seleccion: {operaciones}")
    return arr

def ordenamiento_insercion(arr):
    n=len(arr)
    print(arr)
    operaciones=0
    for i in range(1,n):
        key=arr[i]
        j=i-1
        operaciones+=1
        while j>=0 and key <arr[j]:
            operaciones+=1
            arr[j+1]=arr[j]
            j-=1
            print(arr)
        arr[j+1]=key
        operaciones+=1
        print(arr)
    print(f"Numero de operaciones en ordenamiento insercion: {operaciones}")
    return arr

def ordenamiento_mezcla(arr,operaciones=0):
    print(arr)
    if len(arr)>1:
        mit=len(arr)//2
        arr_izq=arr[:mit]
        arr_der=arr[mit:]
        
        _,operaciones_izq=ordenamiento_mezcla(arr_izq,operaciones)
        operaciones+=operaciones_izq
        _,operaciones_der=ordenamiento_mezcla(arr_der,operaciones)
        operaciones+=operaciones_der

        i=j=k=0

        while i<len(arr_izq) and j<len(arr_der):
            if arr_izq[i] < arr_der[j]:
                arr[k]=arr_izq[i]
                i+=1
            else:
                arr[k]=arr_der[j]
                j+=1
            k+=1
            operaciones+=1
        while i<len(arr_izq):
            arr[k]=arr_izq[i]
            i+=1
            k+=1
            operaciones+=1
               
        while j<len(arr_der):
            arr[k]=arr_der[j]
            i+=1
            k+=1
            operaciones+=1
    return arr,operaciones

def ordenamiento_rapido(arr,operaciones=0):
    if len(arr)<=1:return arr,operaciones
    pivot=arr[len(arr)//2]
    arr_izq=[i for i in arr if i <pivot]
    operaciones+=len(arr_izq)
    arr_mit=[i for i in arr if i ==pivot]
    operaciones+=len(arr_mit)
    arr_der=[i for i in arr if i >pivot]
    operaciones+=len(arr_der)
    arreglo_ordenado_izq,operaciones_izq=ordenamiento_rapido(arr_izq,operaciones)
    operaciones+=operaciones_izq
    arreglo_ordenado_der,operaciones_der=ordenamiento_rapido(arr_der,operaciones)
    operaciones+=operaciones_der
    return arreglo_ordenado_izq+arr_mit+arreglo_ordenado_der,operaciones

# CASOS DESTRUCTIVOS ORDENAMIENTO BURBUJA
def test_burbuja_error_none():
    ordenamiento_burbuja(None)

def test_burbuja_error_string():
    ordenamiento_burbuja("texto")

def test_burbuja_error_entero():
    ordenamiento_burbuja(123)

# CASOS DESTRUCTIVOS ORDENAMIENTO SELECCIÓN
def test_seleccion_error_none():
    ordenamiento_seleccion(None)

def test_seleccion_error_diccionario():
    ordenamiento_seleccion({"a": 1, "b": 2})

def test_seleccion_error_float():
    ordenamiento_seleccion(3.14)

# CASOS DESTRUCTIVOS ORDENAMIENTO INSERCIÓN
def test_insercion_error_none():
    ordenamiento_insercion(None)

def test_insercion_error_set():
    ordenamiento_insercion({1, 2, 3})

def test_insercion_error_tupla_anidada():
    ordenamiento_insercion(((1, 2), (3, 4)))

# CASOS DESTRUCTIVOS ORDENAMIENTO MEZCLA
def test_mezcla_error_none():
    ordenamiento_mezcla(None)

def test_mezcla_error_entero():
    ordenamiento_mezcla(456)

def test_mezcla_error_booleano():
    ordenamiento_mezcla(True)

# CASOS DESTRUCTIVOS ORDENAMIENTO RÁPIDO
def test_rapido_error_none():
    ordenamiento_rapido(None)

def test_rapido_error_string():
    ordenamiento_rapido("abc")

def test_rapido_error_objeto_complejo():
    ordenamiento_rapido([1, [2, 3], 4])