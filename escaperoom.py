nombre = ""
opciones = ""
vida_del_gladiador = 100
vida_del_enemigo = 100
pociones_de_vida = 3
daño_pesado = 15
daño_del_enemigo = 12
turno_gladiador = True

nombre = input("--- BIENVENIDO A LA ARENA ---\nIngrese el nombre del Gladiador: ")
while not nombre.isalpha():
    nombre = input("Error: Solo se permiten letras: ")
while vida_del_gladiador > 0 and vida_del_enemigo > 0:
 while turno_gladiador:
   opciones = input(f"=== INICIO DEL COMBATE ===\n{nombre} (HP: {vida_del_gladiador}) vs Enemigo (HP: {vida_del_enemigo}) | Pociones: {pociones_de_vida}\nElige accion:\n1. Ataque Pesado\n2. Rafaga veloz\n3. Curar\n:")
   while not opciones.isdigit() or opciones < "1" or opciones > "3":
    opciones = input("Error: Ingrese un número válido: ")
   if opciones == "1":
       if vida_del_enemigo < 20:
         vida_del_enemigo = vida_del_enemigo - daño_pesado * 1.5
         print(f"¡Atacaste al enemigo por {daño_pesado * 1.5} puntos de daño!")
       else:        
         vida_del_enemigo = vida_del_enemigo - daño_pesado
         print(f"> ¡Atacaste al enemigo por {daño_pesado} puntos de daño!")
       turno_gladiador = False  
   elif opciones == "2":
      print("> ¡Inicias una ráfaga de golpes!")
      for daño in range(3):
         vida_del_enemigo -= 5
         print("> Golpe conectado por 5 de daño")
      turno_gladiador = False    
   elif opciones == "3":
      if pociones_de_vida > 0:
        if vida_del_gladiador == 100:
         print("Tu vida ya se encuentra al maximo! Pierdes el turno")
        else:
           vida_del_gladiador += 30
           pociones_de_vida -= 1
           if vida_del_gladiador > 100:
              vida_del_gladiador = 100
           print("Has usado 1 pocion! +30HP")    
      else:
         print("No te quedan pociones de vida!")
      turno_gladiador = False
 while not turno_gladiador and vida_del_enemigo > 0:
    vida_del_gladiador -= 12
    print("¡El enemigo te atacó por 12 puntos de daño!")
    turno_gladiador = True
if vida_del_gladiador <= 0:
   print("DERROTA. Has caído en combate.")
   exit()
elif vida_del_gladiador > 0 and vida_del_enemigo <= 0:
   print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
   exit()    
         



