from consumo import ConsumoEnergia
# Importamos la clase ConsumoEnergia desde el archivo consumo.py

def main():
    # Pedimos al usuario el precio del kWh
    precio = float(input("Ingrese el precio del kWh en $: "))
    # Creamos un objeto de la clase ConsumoEnergia
    sistema = ConsumoEnergia(precio)

    # Bucle para registrar varios aparatos
    while True:
        # Pedimos datos del aparato
        nombre = input("\nNombre del aparato: ")
        potencia = float(input("Potencia en watts: "))
        horas = float(input("Horas de uso al día: "))

        # Agregamos el aparato al sistema
        sistema.agregar_aparato(nombre, potencia, horas)

        # Preguntamos si quiere seguir ingresando más aparatos
        cont = input("¿Desea ingresar otro aparato? (s/n): ")
        if cont.lower() != "s":  # Si responde distinto a "s", se detiene
            break

    # Genera el reporte final con todos los aparatos ingresados
    sistema.reporte()

# Punto de entrada del programa
if __name__ == "__main__":
    main()
