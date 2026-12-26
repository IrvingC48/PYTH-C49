#Sistema que convierte importes entre Dólares, Euros y Pesos (o tu moneda local)
import conversor
import tasas #Solo para mostrar las opciones disponibles.

def iniciar_programa():
    print("--- CONVERSOR DE MONEDAS ---")
    print(f'Mostrar monedas disponibles: {list(tasas.TASAS.keys())}')

    try:
        origen = input("Moneda de origen (ej. MXN):").upper()
        destino = input("Moneda de destino (ej. USD):").upper()
        monto = float(input("Cantidad a convertir:"))

        resultado = conversor.realizar_conversion(monto, origen, destino)

        if resultado is not None:
            print(f"\Resultado: {monto} {origen} son equivalentes a {resultado:.2f} {destino}.")
        else:
            print(f'\Error: Por favor ingresa una moneda válida para el origen y destino.')
    except ValueError:
        print("Error: Por favor ingresa un número válido para el monto.")

if __name__ == "__main__":
    iniciar_programa()