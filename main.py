from Clases.areas import Areas

def menu():
    print("\n--- Cálculo de Áreas ---")
    print("1. Área de un Triángulo")
    print("2. Área de un Rectángulo")
    print("3. Área de un Círculo")
    print("4. Salir")

def main():
    calculadora = Areas()
    while True:
        menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            area = calculadora.leer_datos_triangulo()
            print(f"El área del triángulo es: {area:.2f}")
        elif opcion == "2":
            area = calculadora.leer_datos_rectangulo()
            print(f"El área del rectángulo es: {area:.2f}")
        elif opcion == "3":
            area = calculadora.leer_datos_circulo()
            print(f"El área del círculo es: {area:.2f}")
        elif opcion == "4":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida, intente de nuevo.")

if __name__ == "__main__":
    main()
