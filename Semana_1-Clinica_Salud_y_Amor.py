def calcular_total(cant_nut, cant_est):
    precio_nut = 10000  # CLP
    precio_est = 5000   # CLP
    return (cant_nut * precio_nut) + (cant_est * precio_est)


def calcular_descuento(total):
    if total > 80000:
        return total * 0.2
    return 0


def formato_clp(valor):
    return f"${valor:,.0f}".replace(",", ".")


print(" Clínica Salud y Amor")

while True:
    print("\nRegistro de paciente")

    nombre = input("Ingrese nombre del paciente: ")

    try:
        cant_nut = int(input("Cantidad de estudios de Nutrición ($10.000 c/u): "))
        cant_est = int(input("Cantidad de estudios de Estética ($5.000 c/u): "))
    except ValueError:
        print("Error: Debe ingresar números válidos.")
        continue

    total = calcular_total(cant_nut, cant_est)
    descuento = calcular_descuento(total)
    total_pagar = total - descuento

    print("\nResumen del Paciente:")
    print(f"Paciente: {nombre}")
    print(f"Total sin descuento: {formato_clp(total)} CLP")
    print(f"Descuento aplicado: {formato_clp(descuento)} CLP")
    print(f"Total a pagar: {formato_clp(total_pagar)} CLP")

    continuar = input("\n¿Desea ingresar otro paciente? (si/no): ").lower()
    if continuar == "no":
        print("\nGracias por usar el sistema de Clínica Salud y Amor.")
        break