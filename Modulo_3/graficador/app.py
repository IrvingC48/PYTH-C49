from generador_datos import obtener_datos
from graficador_plt import crear_grafica_barras

def main():
    print('---Iniciando App---')

    try:
        #1. Obtener los datos del primer módulo
        df = obtener_datos()

        #2. Generar una validación simple
        if not df.empty:

            #3. Pasar el df al módulo de graficación
            crear_grafica_barras(df, 'age', 'anxiety_score')
        else:
            print("Error: El Dataframe está vacío.")
    except Exception as e:
        print(f"Error al obtener los datos: {e}")
    print('---Fin de la ejecución---')

if __name__ == "__main__":
    main()