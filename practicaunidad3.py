#punto 1
total_con_descuento = 0
total_sin_descuento = 0
total_ahorrado = 0
productos = []

while True:
    nombre = input("Ingrese su nombre: ")
    if nombre.isalpha(): #valida que tenga solo letras
        break
    else:
        print("Por favor, ingrese sólo letras.")

while True:
    cant_productos_str = input("¿Cuantos productos desea agregar?: ")
    if(cant_productos_str.isdigit() and cant_productos_str != "" and int(cant_productos_str) > 0):
        cant_productos = int(cant_productos_str)
        print(f"Va a ingresar {cant_productos} productos.")
        break
    else: 
        print("ERROR, ingrese sólo números mayores a 0.")

for i in range(cant_productos):
    while True:
        precio_prod_str = input(f"Indique el precio del producto {i + 1}: ")
        if(precio_prod_str.replace(".", "").isdigit() and precio_prod_str != "" and float(precio_prod_str) > 0):
            precio_prod = float(precio_prod_str)
            if precio_prod > 0:
                total_sin_descuento += precio_prod              
                print("Ingresado")
                break
            else:
                print("ERROR, ingrese sólo números mayores a 0")

    while True:
        descuento = input("¿Dicho producto tiene descuento? S/N").lower()
        if descuento == "s":
            total_con_descuento += precio_prod * 0.9
            productos.append((i + 1, precio_prod, "s"))
            break
        elif descuento == "n":
            total_con_descuento += precio_prod
            productos.append((i + 1, precio_prod, "n"))
            break
        else:
            print("Por favor, ingrese una opción válida.")

print(f"\nNombre del cliente: {nombre}")
print(f"Cantidad de productos: {cant_productos}")
for num, precio, descuento in productos:
    print(f"Producto: {num} - Precio: {precio} - Descuento (s/n): {descuento}")

print(f"Total sin descuentos: ${total_sin_descuento:.2f}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro total: ${total_sin_descuento - total_con_descuento:.2f}")
print(f"Promedio por producto: ${total_con_descuento/cant_productos:.2f}")

#punto2

usuario_correcto = "alumno"
clave_correcta = "python123"
intentos = 0
max_intentos = 3
acceso_concedido = False

while intentos < max_intentos:
    usuario = input("Ingrese su usuario: ")
    clave = input ("Ingrese su clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso consedido.")
        acceso_concedido = True
        break
    else:    
        intentos += 1
        print("Acceso denegado, intente nuevamente. Tiene 3 intentos máximo o su cuenta será bloqueada.")

if not acceso_concedido:
    print("Cuenta bloquedada.")

else:
    while True:
        print('''Seleccione la opción que desee:
            1. Ver estado de inscripción
            2. Cambiar clave
            3. Mostrar mensaje motivacional
            4. Salir
            ''')
        opcion=input("Ingrese la opción que desee: ")

        match opcion:
            case "1":
                print("Inscripto")
            case "2":
                while True:
                    clave_nueva = input ("Cree una nueva clave (mínimo 6 caracteres): ")
                    if len(clave_nueva) < 6:
                        print("La clave debe tener al menos 6 caracteres, intente nuevamente.")
                        continue
                    confirmar = input("Confirme la nuueva clave: ")
                    if clave_nueva != confirmar:
                        print("Las claves no coindiden. Intente nuevamente.")
                        continue
                    clave_correcta = clave_nueva
                    print("Clave cambiada exitosamente.")
                    break
            case "3":
                print("No tengas miedo de fallar, tené miedo de no intentarlo.")
            case "4":
                print("Gracias, saliendo del sistema...")
                break
            case _:
                print("Por favor, seleccione una opción válida. Elija la opción que desee:")

#punto3

lunes1 =" "
lunes2 =" "
lunes3 = " "
lunes4= " "

martes1= " "
martes2= " "
martes3= " "

operador = input("Ingrese el nombre del operador: ").strip().capitalize()
while not operador.isalpha():
    print("Por favor, utilice solo letras")
    operador = input("Ingrese el nombre del operador: ").strip().capitalize()

print(f"Gestión de turnos atendido por {operador}")
#por qué el while true no va antes? porque si el menú fuese adentro de lo anterior, pediría constantemente el nombre
while True:
    print('''Seleccione la opción que desee:
          1. Reservar turno
          2. Cancelar turno (por nombre)
          3. Ver agenda del día
          4. Ver resumen general
          5. Cerrar sistema
          ''')
    opcion=input("Ingrese la opción que desee: ")

    match opcion:
        case "1":
            while True:
                print('''Elija el día de la reserva:
                    1. Lunes
                    2. Martes 
                    ''') 
                dia = input("Ingrese una opción válida. Elija el día: ")
                match dia:
                    case "1":
                        nombre_paciente = input("Ingrese el nombre del paciente: ").strip().capitalize()
                        while not nombre_paciente.isalpha():
                            print("El nombre ingresado no es válido")
                            nombre_paciente = input("Ingrese el nombre del paciente: ").strip().capitalize()
                        if nombre_paciente == "lunes1" or nombre_paciente == "lunes2" or nombre_paciente == "lunes3" or nombre_paciente == "lunes4":
                            print("El paciente ya tiene turno reservado")
                        else:
                            if lunes1==" ":
                                lunes1 = nombre_paciente
                                print("Se agendó en el primer turno.")
                            elif lunes2 == " ":
                                lunes2 = nombre_paciente
                                print("Se agendó en el segundo turno.")
                            elif lunes3 == " ":
                                lunes3 = nombre_paciente
                                print("Se agendó en el tercer turno.")
                            elif lunes4 == " ":  
                                lunes4 = nombre_paciente
                                print("Se agendó en el cuarto turno.")
                            else:
                                print("No hay turnos disponibles en tal fecha.")
                        break

                    case"2":
                        nombre_paciente = input("Ingrese el nombre del paciente: ").strip().capitalize()
                        while not nombre_paciente.isalpha():
                            print("El nombre ingresado no es válido.")
                            nombre_paciente = input("Ingrese el nombre del paciente: ").strip().capitalize()
                        if nombre_paciente == "martes1" or nombre_paciente == "martes2" or nombre_paciente == "martes3":
                            print("El paciente ya tiene turno reservado")
                            break
                        else:
                            if martes1==" ":
                                martes1 = nombre_paciente
                                print("Se agendó en el primer turno.")
                            elif martes2 == " ":
                                martes2 = nombre_paciente
                                print("Se agendó en el segundo turno.")
                            elif martes3 == " ":
                                martes3 = nombre_paciente
                                print("Se agendó en el tercer turno.")
                            else:
                                print("No hay turnos disponibles en tal fecha.")
                        break
                    case _:
                        print("La opción ingresada no es válida, elija un día: ")       
        case"2":
            while True:
                print('''Elija el día a cancelar:
                    1. Lunes
                    2. Martes 
                    ''') 
                dia = input("Ingrese una opción válida. Elija el día: ")
                match dia:
                    case "1":
                        nombre_paciente = input("Ingrese el nombre del paciente: ").strip().capitalize()
                        while not nombre_paciente.isalpha():
                            print("El nombre ingresado no es válido.")
                            nombre_paciente = input("Ingrese el nombre del paciente: ").strip().capitalize()
                        if nombre_paciente == lunes1:
                            lunes1 = " " 
                            print("El primer turno del día lunes fue cancelado.")
                        elif nombre_paciente == lunes2:
                            lunes2 = " " 
                            print("El segundo turno del día lunes fue cancelado.")
                        elif nombre_paciente == lunes3:
                            lunes3 = " " 
                            print("El tercer turno del día lunes fue cancelado.")
                        elif nombre_paciente == lunes4:
                            lunes4 = " " 
                            print("El cuarto turno del día lunes fue cancelado.")
                        else:
                            print(f"El paciente {nombre_paciente} no tiene turno reservado el día lunes.")
                        break
                    case "2":
                        nombre_paciente = input("Ingrese el nombre del paciente: ").strip().capitalize()
                        while not nombre_paciente.isalpha():
                            print("El nombre ingresado no es válido.")
                            nombre_paciente = input("Ingrese el nombre del paciente: ").strip().capitalize()
                        if nombre_paciente == martes1:
                            martes1 = " " 
                            print("El primer turno del día martes fue cancelado.")
                        elif nombre_paciente == martes2:
                            martes2 = " " 
                            print("El segundo turno del día martes fue cancelado.")
                        elif nombre_paciente == martes3:
                            martes3 = " " 
                            print("El tercer turno del día martes fue cancelado.")
                        else:
                            print(f"El paciente {nombre_paciente} no tiene turno reservado el día martes.")
                        break
                    case _:
                        print("El valor ingresado no es válido.")
        
        case"3":
            print(f'''Agenda del día lunes:
                  Lunes 1. {lunes1}
                  Lunes 2. {lunes2}
                  Lunes 3. {lunes3}
                  Lunes 4. {lunes4}
                  ''')
            print(f'''Agenda del día martes:
                  Martes 1. {martes1}
                  Martes 2. {martes2}
                  Martes 3. {martes3}
                  ''')
            
        case"4":
            lunes_ocupados = 0
            if lunes1 != " ":
                lunes_ocupados += 1
            if lunes2 != " ":
                lunes_ocupados += 1
            if lunes3 != " ":
                lunes_ocupados += 1
            if lunes4 != " ":
                lunes_ocupados += 1
            
            if lunes_ocupados == 0:
                print("Los días lunes no hay turnos ocupados.")
            
            martes_ocupados = 0
            if martes1 != " ":
                martes_ocupados += 1
            if martes2 != " ":
                martes_ocupados += 1
            if martes3 != " ":
                martes_ocupados += 1
            if martes_ocupados == 0:
                print("Los días martes no hay turnos ocupados.")

            lunes_disponibles = 0
            if lunes1 == " ":
                lunes_disponibles += 1
            if lunes2 == " ":
                lunes_disponibles += 1
            if lunes3 == " ":
                lunes_disponibles += 1
            if lunes4 == " ":
                lunes_disponibles += 1
            
            if lunes_disponibles == 0:
                print("Los días lunes no hay turnos disponibles.")
            
            martes_disponibles = 0
            if martes1 == " ":
                martes_disponibles += 1
            if martes2 == " ":
                martes_disponibles += 1
            if martes3 == " ":
                martes_disponibles += 1
                
            if martes_disponibles == 0:
                print("Los días martes no hay turnos disponibles.")
            
            print(f'''Resumen general:
                Turnos ocupados del día lunes: {lunes_ocupados}
                Turnos ocupados del día martes: {martes_ocupados}
                Turnos disponibles del día lunes: {lunes_disponibles}
                Turnos disponibles del día martes: {martes_disponibles}
                  ''')
            if lunes_ocupados > martes_ocupados:
                print("El día lunes está más ocupado que el día martes.")
            elif lunes_ocupados < martes_ocupados:
                print("El día martes está más ocupado que el día lunes.")
            else:
                print("El día lunes y martes están igualmente ocupados")      
        
        case"5":
            print("Gracias, saliendo del sistema...")
            break
        case _:
            print("Por favor, seleccione una opción válida. Elija la opción que desee:")

#punto4

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
anti_spam = 0

nombre = input("Ingrese su nombre: ")
while not nombre.isalpha():
    print("Por favor, utilice solo letras")
    nombre = input("Ingrese el nombre del operador: ").strip().capitalize()

print(f"¡Bienvenido al Escape Room {nombre}: La Bóveda!")
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    print(f''' Estado -> energía: {energia}, tiempo: {tiempo}, cerraduras abiertas: {cerraduras_abiertas}, alarma: {alarma}
          1. Forzar cerradura (costo: -20 energía, -2 tiempo)
          2. Hackear panel (costo: -10 energía, -3 tiempo)
          3. Descansar  
          ''')
    
    opcion = input("Seleccione una opción (1, 2, 3): ")
    while not opcion.isdigit() or opcion not in ("1", "2", "3"):
        print("Opción inválida.")
        opcion = input("Seleccione una opción (1, 2, 3): ")
    
    match opcion:
        case "1":
            energia -= 20
            tiempo -= 2
            anti_spam += 1
            if anti_spam == 3:
                alarma = True
                print("¡Se activó la alarma! La cerradura se trabó.")
                continue
            else:
                if energia < 40:
                    num = input("Ingrese un número del 1 al 3: ")
                    while not num.isdigit() or num not in ("1", "2", "3"):
                        print("Por favor seleccione una opción válida (1, 2, 3): ")
                        num = input("Ingrese un número del 1 al 3: ")
                    if int(num) == 3:
                        alarma = True
                        print("¡Se activó la alarma!")
                    else:
                        if cerraduras_abiertas < 3:
                            cerraduras_abiertas += 1
                            print("Cerradura forzada con éxito.")        
        
        case "2":
            energia -= 10
            tiempo -= 3
            anti_spam = 0
            print("Hackeando panel...")
            for i in range (1, 5):
                codigo_parcial += "A"
                print(f"Paso {i}: codigo parcial = {codigo_parcial}")
            if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
                cerraduras_abiertas += 1
                codigo_parcial = ""
                print("Hackeo exitoso! Se abrió una cerradura")
        
        case "3":
            tiempo -= 1
            energia += 15
            if energia > 100:
                energia = 100
            if alarma:
                energia -= 10
                print("Descansaste, pero la alarma activa te drenó energía extra.")
            else:
                print("Descansaste y recuperaste energía.")
            anti_spam = 0
            if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
                print("El sistema se bloqueó por la alarma, DERROTA.")
                break
                    
        case _:
            print("Seleccione una opción válida: ")

    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        print("El sistema se bloqueó por la alarma, DERROTA.")
        break


if cerraduras_abiertas == 3:
    print("¡VICTORIA! Abriste la bóveda.")
elif energia <= 0 or tiempo <= 0:
    print("¡DERROTA! Te quedaste sin recursos.")

#punto5

nombre = input("Ingrese el nombre del gladiador: ")
while not nombre.isalpha():
    print("Error: Solo se permiten letras")
    nombre = input("Ingrese el nombre del gladiador: ").capitalize()


vida_gladiador = 100        
vida_enemigo = 100        
pociones = 3              
daño_pesado = 15         
daño_enemigo = 12        
turno_jugador = True     


while vida_gladiador > 0 and vida_enemigo > 0:

    if turno_jugador:
        print(f"\n{nombre} HP: {vida_gladiador} | Enemigo HP: {vida_enemigo} | Pociones: {pociones}")
        print("1. Ataque Pesado")
        print("2. Ráfaga Veloz")
        print("3. Curar")

        opcion = input("Seleccione una opción: ")

        
        while not opcion.isdigit() or opcion not in ("1", "2", "3"):
            print("Error: opción inválida")
            opcion = input("Seleccione una opción: ")

        
        if opcion == "1":
            danio_final = daño_pesado

            if vida_enemigo < 20:
                danio_final = daño_pesado * 1.5  

            vida_enemigo -= int(danio_final)
            print(f"¡Atacaste al enemigo por {danio_final} puntos de daño!")

        elif opcion == "2":
            print("¡Ráfaga veloz!")
            for i in range(3):
                vida_enemigo -= 5
                print(" > Golpe conectado por 5 de daño")

        elif opcion == "3":
            if pociones > 0:
                vida_gladiador += 30
                pociones -= 1
                print("Te curaste 30 puntos de vida")
            else:
                print("¡No quedan pociones!")

        turno_jugador = False 

    else:
        vida_gladiador -= daño_enemigo
        print(f"¡El enemigo te atacó por {daño_enemigo} puntos de daño!")
        turno_jugador = True  

if vida_gladiador > 0:
    print(f"\n¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("\nDERROTA. Has caído en combate.")

