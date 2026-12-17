def getProducto(ventas, nombreProducto):
    productoSeleccionado = []
    i = 0
    while nombreProducto not in ventas[i] and i < (len(ventas)):
        i += 1
        if i == (len(ventas)):
            productoSeleccionado = []
        else:
            productoSeleccionado = ventas[i]
    return productoSeleccionado


def calcular_ingresos(productoSeleccionado):
    ingreso_total = int(productoSeleccionado[1]) * float(productoSeleccionado[2])
    return ingreso_total


ventas = [
    ["portátil", 150, 799.99, 4.5],
    ["smartphone", 250, 599.99, 4.3],
    ["auriculares", 400, 49.99, 4.0],
    ["tablet", 120, 299.99, 3.9],
    ["monitor", 180, 199.99, 4.2],
    ["smartwatch", 220, 149.99, 4.1],
    ["teclado mecánico", 300, 89.99, 4.4],
    ["ratón gaming", 350, 59.99, 4.0],
    ["cámara digital", 90, 999.99, 4.6],
    ["consola", 200, 399.99, 4.7]
]

nombreProducto = input("dime el nombre del producto:").lower()

getProducto(ventas, nombreProducto)
productoSeleccionado = getProducto(ventas, nombreProducto)
print (productoSeleccionado)
#calcular_ingresos(ventas, nombreProducto)