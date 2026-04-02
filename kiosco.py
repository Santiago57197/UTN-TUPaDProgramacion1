nombr = ""
cantidprod = ""
descuento = ""
precios_descuento = []
precios_sin_descuento = []
#Bloque para el ingreso de nombre
nombr = input("Ingrese su nombre: ")
while not nombr.isalpha():
    nombr = input("Ingrese solo letras: ")
#Bloque para el ingreso de productos a comprar   
cantidprod = input("Ingrese la cantidad de productos a comprar: ")
while not cantidprod.isdigit() or int(cantidprod) <= 0:
    cantidprod = input("Ingrese solo numeros que sean mayores que 0: ")
#Convertimos el hilo ingresado en entero para for
cantidprod = int(cantidprod)
#Calculamos el descuento y lo asignamos a sus correspondientes listas
for productos in range(cantidprod):
       precio = input("Ingrese el precio del producto: ")
       while not precio.isdigit() or int(precio) <= 0:
          precio = input("Ingrese solo numeros que sean mayores que 0: ")
       precio = int(precio)     
       descuento = input("El producto posee descuento? S/N: ").lower()
       while descuento not in ["s", "n"]:
          descuento = input("Ingrese solamente s o n: ")
       precios_sin_descuento.append(precio)
       if descuento == "s":
           precios_descuento.append(precio * 0.9)  
       else:
           precios_descuento.append(precio)
#Mostramos el mensaje            
print(f"Cliente: {nombr}\nCantidad de productos: {cantidprod}")
for productos in range(cantidprod):
    if precios_descuento[productos] > 0:
        descuento = "s"
    else:
        descuento = "n"    
    print(f"Producto {productos + 1} - Precio: {precios_sin_descuento[productos]} Descuento (S/N) : {descuento}")
    suma_sin_descuento = sum(precios_sin_descuento)
    suma_con_descuento = sum(precios_descuento)
print(f"Total sin descuentos: ${suma_sin_descuento}\nTotal con descuentos: ${suma_con_descuento}\nAhorro: {suma_sin_descuento - suma_con_descuento}\nPromedio por producto: {(suma_con_descuento / cantidprod):.2f}  ")              