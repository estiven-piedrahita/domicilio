nombre = input(" Buen dia,  ingresa tu nombre : ")

print(f"!! Bienvenidos al restaurante {nombre} !!\n")

# aca ilustro el menu 
while True:
    print("=== MENU PRINCIPAL ===\n")
    print("1. Hamburguesa   ($18.000)")
    print("2. Pizza         ($25.000)")
    print("3. Salchipapa    ($15.000)")
    print("4. Perros calientes  ($12.000)\n")
    
    pedido = input("Pide algo de nuestro maravilloso menú: ")
    
    # segun lo que el usuario elija se denominan las variables comida y precio

    if pedido == "1":
        comida = "Hamburguesa"
        precio = 18000
        break
    elif pedido == "2":
        comida = "Pizza"
        precio = 25000
        break
    elif pedido == "3":
        comida = "Salchipapa"
        precio = 15000
        break
    elif pedido == "4":
        comida = "Perros calientes"
        precio = 12000
        break
    else:
        print("== Opción inválida, vuelve a intentarlo ==\n")


while True:
    try:
        cantidad = int(input("¿Cuántas unidades quieres?: "))
        if cantidad > 0:
            break
        else:
            print("Debe ser un número positivo.")
    except ValueError:
        print("--- SOLO DATOS NUMÉRICOS ---")

nombre = input("¿ingresa tu nombre completo ?: ")
direccion = input("¿cual es tu direccion ?: ")

while True:
    try:
        telefono = int(input("¿Número telefónico para comunicarnos contigo?: "))
        break
    except ValueError:
        print("--- SOLO DATOS NUMÉRICOS ---")

# esto es para verificar si la orden esta correcta
while True:
    print("\nPor favor, verifica que la información esté correcta:")
    print(f"Orden: {comida}")
    print(f"Unidades: {cantidad}")
    print(f"Nombre: {nombre}")
    print(f"Dirección: {direccion}")
    print(f"Teléfono: {telefono}\n")

    confirmar = input("¿verifica que tu pedido este correcto ? si/no: ").lower()

    if confirmar == "si":
        break
    elif confirmar == "no":
        print("\n vuelve a ingresar tus datos .\n")

        nombre = input("¿ingresa tu nombre completo ?: ")
        direccion = input("¿cual es tu Dirección?: ")

        while True:
            try:
                telefono = int(input("¿ingrese el numero  telefónico para comunicarnos contigo?: "))
                break
            except ValueError:
                print("--- SOLO DATOS NUMÉRICOS ---")
    else:
        print("Por favor, responde con 'si' o 'no'.")

# metodo de pago
while True:
    print("\n=== MÉTODO DE PAGO ===")
    pago = input("¿Trasferencia o efectivo?: ").lower()
    if pago == "transferencia":
        break
    elif pago == "efectivo":
        break
    else:
        print("Dato inválido, inténtalo de nuevo.")


subtotal = precio * cantidad
domicilio = 3000
total = subtotal + domicilio

print("\n=== DETALLE DE TU PEDIDO ===")
print(f"Comida: {comida}")
print(f"Unidades: {cantidad}")
print(f"Precio unitario: ${precio:,}")
print(f"Subtotal: ${subtotal:,}")
print(f"Costo de domicilio: ${domicilio:,}")
print(f"TOTAL A PAGAR: ${total:,}")
print(f"Método de pago: {pago}")


tiempo = 30

print(f"\nGracias {nombre} por tu pedido ")
print(f"Tu {comida} llegará a {direccion} en aproximadamente {tiempo} minutos.")
print("¡Esperamos que disfrutes tu comida! ")



#CAMBIOS HECHOS
def hola():
    pass