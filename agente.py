energia = 100
tiempo = 12
cerraduras_abiertas = 0
cerraduras_seguidas = 0
alarma = False
codigo_parcial = ""
nombre = ""
opciones = ""
numero = ""
while not nombre.isalpha():
    nombre = input("Ingrese el nombre del agente: ")
while not alarma:
  if tiempo <= 0 or energia <= 0:
      print("Perdiste")
      exit()
  opciones = input("1. Forzar cerradura    2. Hackear panel    3. Descansar\n:")
  if not opciones.isdigit():
     print("Ingrese solo numeros entre 1 y 3") 
  elif opciones > "3" or opciones < "1":
     print("Numero fuera de rango")   

  match opciones:
     case "1":
        while True:
           if energia <= 40:
              numero = input("Cuidado! Riesgo de alarma. Ingrese un numero entre el 1 y el 3\n:")
              while not numero.isdigit() or numero < "1" or numero > "3":
               numero = input("Cuidado! Riesgo de alarma. Ingrese un numero entre el 1 y el 3\n:")
           else:  
            numero = input("Ingrese un numero entre el 1 y el 3\n:")
            while not numero.isdigit() or numero < "1" or numero > "3":
             numero = input("Ingrese solo numeros entre 1 y 3\n:")  
           if numero == "1" or numero == "2" or numero == "3":
               cerraduras_seguidas += 1
               cerraduras_abiertas += 1
               energia -= 20
               tiempo -= 2
               if cerraduras_seguidas < 3:
                if energia < 40 and numero == "3":
                  print("Activaste la alarma! Perdiste")
                  exit()
                else:
                   print(f"Cerradura desbloqueada con exito! {cerraduras_abiertas}/3")
                   if cerraduras_abiertas == 3:
                    print("Ganaste")
                    exit()
                   break 
               else:
                   print("Forzaste la cerradura 3 veces seguidas, perdiste")
                   exit()
           else:
              print("Numero fuera de rango")
     case "2":
       energia -= 10
       tiempo -= 3
       cerraduras_seguidas = 0
       print("Hackeando panel...")
       for i in range(4):
           codigo_parcial += "A"
           print("Progreso del codigo:", codigo_parcial)

       if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
           cerraduras_abiertas += 1
           print("El panel abrio una cerradura automaticamente!")
           print(f"Cerraduras abiertas: {cerraduras_abiertas}/3")

           if cerraduras_abiertas == 3:
               print("Ganaste!")
               exit()
     case "3":
        energia += 15
        if energia > 100:
            energia = 100

        tiempo -= 1
        cerraduras_seguidas = 0

        if alarma:
            energia -= 10
            print("La alarma sigue activa! Descansar consume energia extra.")

        print("Descansaste.")
        print("Energia:", energia)
        print("Tiempo:", tiempo)          


        
