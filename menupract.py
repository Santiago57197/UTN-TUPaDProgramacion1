usuario = ""
clave = ""
confirmacion = ""
valor = 0
opciones = ""
for intentos in range(3):
    usuario = input("Ingrese su usuario: ")
    clave = input("Ingrese su clave: ")
    valor += 1
    if usuario != "alumno" or clave != "python123":
        print(f"Intento {intentos + 1}/3 - Usuario: {usuario}\nClave: {clave}\nError: credenciales inválidas.")
    else:
        print(f"Intento {intentos + 1}/3 - Usuario: {usuario}\nClave: {clave}\nAcceso concedido.")
        break    
if valor == 3:
    print("Cuenta Bloqueada")
    exit()
while True:
   opciones = input("1) Estado   2) Cambiar Clave   3) Mensaje   4)Salir\n:")
   if opciones == "1":
           print("Inscripto")
           input("Presione enter para continuar")
   elif opciones == "2":
           while True:
              clave = input("Ingrese su nueva clave: ")
              confirmacion = input("Ingresela nuevamente para confirmar: ")
              if clave != confirmacion:
                 print("Las claves son diferentes! Ingreselas nuevamente\n")
              elif len(clave) < 6:
                 print("La nueva clave debe tener minimo 6 caracteres")   
              else:
                  print("La clave se ha cambiado correctamente!")
                  break
   elif opciones == "3":
           print("Sigue intentando incluso cuando parezca dificil; la constancia vence al talento. Persevera y triunfaras")
           input("Presione enter para continuar")
   elif opciones == "4":
           break
   elif not opciones.isdigit():
           print("Error: Ingrese un numero valido\n")
   else:
        print("Error: Fuera de rango\n")            
                 

