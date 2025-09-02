class ConsumoEnergia:
    def __init__(self, precio_kwh):
        # Constructor de la clase
        # precio_kwh = costo por cada kWh de energía (ej. $0.12)
        self.precio_kwh = precio_kwh
        self.aparatos = []  # Lista donde se guardarán los aparatos registrados

    def agregar_aparato(self, nombre, potencia_w, horas_dia):
        """Registra un aparato en la lista"""
        # Cada aparato se guarda como un diccionario con sus datos
        self.aparatos.append({
            "nombre": nombre,         # Nombre del aparato (ej: "Televisor")
            "potencia_w": potencia_w, # Potencia en watts (W)
            "horas_dia": horas_dia    # Horas de uso al día
        })

    def calcular_consumo(self, aparato):
        """Devuelve consumo mensual en kWh"""
        # Fórmula: (Potencia en W * horas de uso por día * 30 días) / 1000
        # Se divide entre 1000 para convertir de Wh a kWh
        return (aparato["potencia_w"] * aparato["horas_dia"] * 30) / 1000

    def calcular_costo(self, aparato):
        """Devuelve costo mensual en $"""
        # Multiplica el consumo mensual en kWh por el precio del kWh
        return self.calcular_consumo(aparato) * self.precio_kwh

    def reporte(self):
        # Genera un reporte de consumo de todos los aparatos
        print("\n===== REPORTE DE CONSUMO ENERGÉTICO =====")
        consumo_total = 0  # Variable para acumular consumo total
        costo_total = 0    # Variable para acumular costo total

        # Recorre cada aparato registrado
        for a in self.aparatos:
            consumo = self.calcular_consumo(a)  # Calcula consumo mensual en kWh
            costo = self.calcular_costo(a)      # Calcula costo mensual en $
            consumo_total += consumo            # Acumula consumo
            costo_total += costo                # Acumula costo

            # Muestra datos del aparato
            print(f"{a['nombre']}: {consumo:.2f} kWh | ${costo:.2f}")

        # Muestra el resumen global
        print("\n--- RESUMEN ---")
        print(f"Consumo total: {consumo_total:.2f} kWh")
        print(f"Gasto mensual: ${costo_total:.2f}")
