#Caso de uso: Algoritmo de Optimización de rutas
#Simular la búsqueda de "tesoros" en diferentes puntos de una ruta, optimizando la búsqueda.
#   al parar cuando encuentra un tesoro de alto valor.

#Reglas del algoritmo:
#1. Se utilizaran una lista de tuplas, donde una tupla representa un punto de la ruta
#   (coordenada, valor_tesoro)
#2. Ciclo anidado:
#   - El ciclo for exterior itera sobre las diferentes rutas a explorar.
#   - El ciclo for interior itera sobre cada punto de la ruta actual.
#3. if, else: Determina si el valor del tesoro es suficientemente alto para detener la búsqueda (valor_tesoro >= 100)
#4. Si se encuentra un tesoro con un valor suficientemente alto (>=100), se utiliza el break
#   para detener inmediatamente la exploración de la ruta.
#   Si un punto de la ruta actual no es accesible (valor_tesoro = 0): se utiliza el continue

rutas_exploracion = [
    #Ruta 1
    [("A1", 50), ("A2", 90), ("A3", 160), ("A4", 20)],   #0
    #   0           1               2               3
    #Ruta 2
    [("B1", 10), ("B2", 0), ("B3", 40), ("B4", 75)],     #1
    #Ruta 3
    [("C1", 10), ("C2", 20), ("C3", 30), ("C4", 88)],    #2
    #Ruta 4
    [("D1", 150), ("D2", 10), ("D3", 20)]                #3
]

print(rutas_exploracion[2][3][1])
#xml["birds"]["owl id"][0] #["species"][0]

valor_objetivo = 100 #El valor mínimo para detener la búsqueda

# print("--- Iniciando el optimizador de búsqueda de tesoros ---")
# print(f"El valor mínimo para optimizar la búsqueda es: {valor_objetivo}.\n")

# for dato in enumerate(rutas_exploracion):
#     print(dato)

for indice_ruta, ruta in enumerate(rutas_exploracion):
    nombre_ruta = f'Ruta {indice_ruta + 1}'
    print(f'Explorando: {nombre_ruta} ({len(ruta)}) puntos.')
    print('='*50)

    encontrado_objetivo = False

    for coordenada, valor in ruta:
        if valor == 0:
            continue
        print(f'--- Analizando punto {coordenada} | Valor del tesoro: {valor} ---')

        if valor >= valor_objetivo:
            print(f'    *** !ÉXITO! Tesoro de {valor} encontrado en {coordenada} ***')
            encontrado_objetivo = True
            break
        else:
            print(f'  [INFO] Valor bajo. Continuar la búsqueda en {nombre_ruta}...')

    if encontrado_objetivo:
        print(f'\nRESUMEN: {nombre_ruta} optimizada. Éxito temprano.')
    else:
        print(f'\nRESUMEN: {nombre_ruta} completada. Objetivo no alcanzado.')
    print(f"{'-'*50}\n")

print('\n-- Proceso de Optimización finalidado --')