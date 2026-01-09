# Funciones para interfaz de consola:

from clases import inventario
from clases.cliente import Cliente
from clases.inventario import Inventario
from clases.mascota import Gato, Perro
from clases.producto import Producto
from clases.venta import Venta


def registrar_mascota():
    tipo = input("Ingresa el tipo de mascota (Perro/Gato): ").strip().lower()
    nombre = input("Ingresa el nombre de la mascota: ").strip().title()
    edad = int(input("Ingresa la edad de la mascota: ").strip())
    salud = input("Estado de salud de la mascota: ").strip().lower()
    precio = float(input("Precio de la mascota: "))

    if tipo == "perro":
        raza = input("Ingresa la raza del perro: ").strip().title()
        nivel_de_energia = input("Nivel de energia (Bajo/Medio/Alto): ").strip().lower()
        mascota = Perro(nombre, edad, salud, precio, raza, nivel_de_energia)
    elif tipo == "gato":
        raza = input("Ingresa la raza del gato: ").strip()
        independencia = (
            input("Nivel de independencia (Bajo/Medio/Alto): ").strip().lower()
        )
        mascota = Gato(nombre, edad, salud, precio, raza, independencia)
    else:
        print("Tipo de mascota no reconocido.")
        return None
    return mascota


def registrar_cliente():
    nombre = input("Ingresa el nombre del cliente: ").strip().title()
    direccion = input("Ingresa la dirección del cliente: ").strip()
    telefono = input("Ingresa el teléfono del cliente: ").strip()
    cliente = Cliente(nombre, direccion, telefono)
    return cliente

def registrar_producto():
    nombre = input("Nombre del producto: ").strip().title()
    categoria = input("Categoría del producto: ").strip().title()
    precio = float(input("Precio del producto: ").strip())
    cantidad = int(input("Cantidad: ").strip())
    producto = Producto(nombre, categoria, precio, cantidad)
    return producto


def registrar_venta(clientes, inventario):
    nombre_cliente = input("Nombre del cliente: ").strip().title()
    cliente = next((c for c in clientes if c.nombre == nombre_cliente), None)
    if not cliente:
        print("Cliente no encontrado.")
        return

    productos = []

    print("\nProductos disponibles:")
    for p in inventario.lista_productos:
        if p.cantidad > 0:
            print(f"- {p.nombre} (stock: {p.cantidad})")

    while True:
        nombre_producto = input(
            "\nNombre del producto (deje vacío para terminar): "
        ).strip().title()

        if not nombre_producto:
            break

        producto = next(
            (p for p in inventario.lista_productos if p.nombre == nombre_producto),
            None
        )

        if not producto:
            print("Producto no encontrado.")
            continue

        if producto.cantidad <= 0:
            print(f"No hay stock de {producto.nombre}.")
            continue

        productos.append(producto)
        producto.cantidad -= 1
        print(f"{producto.nombre} agregado. Stock restante: {producto.cantidad}")

    if productos:
        venta = Venta(cliente, productos)
        venta.registrar_venta()
        print("\nLa venta ha sido registrada exitosamente.")
    else:
        print("\nNo se han agregado productos a la venta.")


def mostrar_menu():
    print("\n--- Menú de gestión de Patas Felices ---")
    print("1. Registrar mascota")
    print("2. Registrar cliente")
    print("3. Registrar producto")
    print("4. Registrar venta")
    print("5. Mostrar información acerca de mascotas")
    print("6. Mostrar información acerca de clientes")
    print("7. Mostrar información acerca de productos")
    print("8. Generar alerta de inventario")
    print("9. Salir")


def main():
    mascotas = []
    clientes = []
    inventario = Inventario()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción:")

        if opcion == "1":
            mascota = registrar_mascota()
            if mascota:
                mascotas.append(mascota)
                print("Mascota registrada exitosamente.")
        elif opcion == "2":
            cliente = registrar_cliente()
            if cliente:
                clientes.append(cliente)
                print("Cliente registrado exitosamente.")
        elif opcion == "3":
            producto = registrar_producto()
            if producto:
                inventario.agregar_producto(producto)
                print("Producto registrado exitosamente.")
        elif opcion == "4":
            registrar_venta(clientes, inventario)
        elif opcion == "5":
            for mascota in mascotas:
                print(mascota.mostrar_informacion())
                if isinstance(mascota, Perro) or isinstance (mascota, Gato):
                    print(mascota.mostrar_caracteristicas())
        elif opcion == "6":
            for cliente in clientes:
                print(cliente.mostrar_informacion())
        elif opcion == "7":
            for producto in inventario.lista_productos:
                print(producto.mostrar_informacion())
        elif opcion == "8":
            umbral_minimo = int(input("Ingrese el umbral mínimo de inventario: "))
            print(inventario.generar_alerta(umbral_minimo))
        elif opcion == "9":
            print("Saliendo del programa. Hasta luego!")
            break
        else:
            print("Opción no válida. Por favor, intente de nuevo.")
        
if __name__ == "__main__":
    main()

