#Lunes

lunes1 = "juan"
lunes2 = ""
lunes3 = ""
lunes4 = ""

#Martes

martes1 = ""
martes2 = ""
martes3 = ""

turno = ""
nombre = ""
opciones = ""

nombre = input("Ingrese su nombre porfavor: ")
while not nombre.isalpha():
   nombre = input("Solo letras porfavor: ")

while True:
   opciones = input("1) Reservar turno   2) Cancelar turno   3) Ver agenda del día   4)Ver resumen general   5)Cerrar sistema\n:")

   if opciones == "1":
        turno = input("Elegir dia: 1) Lunes  2) Martes\n:")
        while not turno.isdigit():
           turno = input("Error: Ingrese solo numeros: ")
        while turno > "2" or turno < "1":
           turno = input("Error: Fuera de rango\nIngrese nuevamente: ")   
        nombre = input("Ingrese el nombre del paciente: ")
        while not nombre.isalpha():
          nombre = input("Error: Ingrese solo letras: ") 
        match turno:
          case "1":
               if nombre.lower() == lunes1 or nombre.lower() == lunes2 or nombre.lower() == lunes3 or nombre.lower() == lunes4:
                   print("Ese paciente ya tiene turno el dia Lunes")
               elif lunes1 == "":
                 lunes1 = nombre.lower()
                 print("Turno tomado para el dia Lunes")
                 
               elif lunes2 == "":
                 lunes2 = nombre.lower()
                 print("Turno tomado para el dia Lunes")
               
               elif lunes3 == "":
                 lunes3 = nombre.lower()
                 print("Turno tomado para el dia Lunes")
                 
               elif lunes4 == "":
                 lunes4 = nombre.lower()
                 print("Turno tomado para el dia Lunes")
                 
               else:
                 print("No hay ningun turno disponible para el dia Lunes")
                 
          case "2":
               if nombre.lower() == martes1 or nombre.lower() == martes2 or nombre.lower() == martes3:
                   print("Ese paciente ya tiene turno el dia Martes")
               elif martes1 == "":
                 martes1 = nombre.lower()
                 print("Turno tomado para el dia Martes")
               elif martes2 == "":
                 martes2 = nombre.lower()
                 print("Turno tomado para el dia Martes")
               elif martes3 == "":
                 martes3 = nombre.lower()
                 print("Turno tomado para el dia Martes")
               else:
                 print("No hay ningun turno disponible para el dia Martes")
   elif opciones == "2":
      dia = input("Elegir dia: 1) Lunes  2) Martes\n:")
      while not dia.isdigit():
           dia = input("Error: Ingrese solo numeros: ")
      while dia > "2" or dia < "1":
           dia = input("Error: Fuera de rango\nIngrese nuevamente: ")
      nombre = input("Ingrese el nombre del paciente")
      while not nombre.isalpha():
          nombre = input("Error: Ingrese solo letras: ")
      if dia == "1":
         if lunes1 == nombre.lower():
            lunes1 = ""
            print("Turno cancelado con exito!")
         elif lunes2 == nombre.lower():
            lunes2 = ""
            print("Turno cancelado con exito!")
         elif lunes3 == nombre.lower():
            lunes3 = ""
            print("Turno cancelado con exito!")
         elif lunes4 == nombre.lower():
            lunes4 = ""
            print("Turno cancelado con exito!")  
         else:
            print("Ese nombre no se encuentra registrado")   
      elif dia == "2":
         if martes1 == nombre.lower():
            martes1 = ""
            print("Turno cancelado con exito!")
         elif martes2 == nombre.lower():
            martes2 = ""
            print("Turno cancelado con exito!")
         elif martes3 == nombre.lower():
            martes3 = ""
            print("Turno cancelado con exito!")
         else:
            print("Ese nombre no se encuentra registrado")
   elif opciones == "3":
      dia = input("Elegir dia: 1) Lunes  2) Martes\n:")
      while not dia.isdigit():
           dia = input("Error: Ingrese solo numeros: ")
      while dia > "2" or dia < "1":
           dia = input("Error: Fuera de rango\nIngrese nuevamente: ")
      if dia == "1":
         if lunes1 == "":
            print("Dia Lunes Turno 1: Libre")
         else:
            print("Dia Lunes Turno 1: Ocupado")   
         if lunes2 == "":
            print("Dia Lunes Turno 2: Libre")
         else:
            print("Dia Lunes Turno 1: Ocupado")    
            
         if lunes3 == "":
            print("Dia Lunes Turno 3: Libre")
         else:
            print("Dia Lunes Turno 1: Ocupado")    
            
         if lunes4 == "":
            print("Dia Lunes Turno 4: Libre")
         else:
            print("Dia Lunes Turno 1: Ocupado")    
      if dia == "2":
         if martes1 == "":
            print("Dia Martes Turno 1: Libre")
         else:             
            print("Dia Martes Turno 1: Ocupado")
         if martes2 == "":
            print("Dia Martes Turno 2: Libre")
         else:             
            print("Dia Martes Turno 2: Ocupado")
         if martes3 == "":
            print("Dia Martes Turno 3: Libre")
         else:             
            print("Dia Martes Turno 3: Ocupado")
   elif opciones == "4":
         lunes_libres = 0
         lunes_ocupados = 0
         martes_libres = 0
         martes_ocupados = 0
         if lunes1 == "":
            lunes_libres += 1
         else:
            lunes_ocupados += 1
         if lunes2 == "":
            lunes_libres += 1
         else:
            lunes_ocupados += 1  
         if lunes3 == "":
            lunes_libres += 1
         else:
            lunes_ocupados += 1  
         if lunes4 == "":
            lunes_libres += 1
         else:
            lunes_ocupados += 1
         print(f"El dia lunes tiene {lunes_libres} turnos libres y {lunes_ocupados} turnos ocupados")                          
         if martes1 == "":
            martes_libres += 1
         else:
            martes_ocupados += 1
         if martes2 == "":
            martes_libres += 1
         else:
            martes_ocupados += 1  
         if martes3 == "":
            martes_libres += 1
         else:
            martes_ocupados += 1
         print(f"El dia martes tiene {martes_libres} turnos libres y {martes_ocupados} turnos ocupados")   
         if lunes_libres == martes_libres and martes_ocupados == lunes_ocupados:
           print("Ambos dias estan igual de ocupados")
         elif lunes_libres > martes_libres:
           print("El dia lunes es el que tiene mas turnos libres")
         else:
           print("El dia martes es el que tiene mas turnos libres") 
   elif opciones == "5":
      exit()                  