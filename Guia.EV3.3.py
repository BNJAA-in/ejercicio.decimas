def calcular_horas(hora_ingreso, hora_salida):
    if hora_salida > hora_ingreso:
        return hora_salida - hora_ingreso
    if hora_salida < hora_ingreso:
        return (hora_salida + 24) - hora_ingreso
    return 24 
 
def calcular_cobro(horas):
    horas_a_cobrar = horas
    if horas_a_cobrar > 12:
        horas_a_cobrar = 12
 
    cobro = 0
    for i in range(horas_a_cobrar):
        cobro += 800
 
    if cobro > 8500:
        cobro = 8500
 
    return cobro
 
def formato_clp(numero):
    numero_entero = int(numero)
    texto = str(numero_entero)
    largo = len(texto)
    resultado = ""
    posicion = 0
    for caracter in texto:
        posicion += 1
        faltan = largo - posicion
        resultado = resultado + caracter
        if faltan > 0 and faltan % 3 == 0:
            resultado = resultado + "."
    return "$" + resultado
 
def main():
    monto_total_turno = 0
    contador_vehiculos = 0
 
    ultima_patente = ""
    ultimo_cobro = 0
    hay_ultima_boleta = False
    ultima_boleta_descontada = False
 
    while True:
        print("""
1. Calcular cobro de un vehiculo
2. Aplicar descuento a la ultima boleta
3. Ver resumen del turno
4. Cerrar turno y salir
""")
        try:
            opcion = int(input("Ingrese opcion: "))
        except ValueError:
            print("Opcion no valida")
            continue
 
        if opcion == 1:
            patente = input("Ingrese la patente del vehiculo: ").strip().upper()
            if len(patente) != 6:
                print("Error, la patente debe tener exactamente 6 caracteres")
                continue
 
            try:
                hora_ingreso = int(input("Ingrese hora de ingreso (0-23): "))
                hora_salida = int(input("Ingrese hora de salida (0-23): "))
            except ValueError:
                print("Las horas deben ser numeros enteros")
                continue
 
            if hora_ingreso < 0 or hora_ingreso > 23 or hora_salida < 0 or hora_salida > 23:
                print("Las horas deben estar entre 0 y 23")
                continue
 
            horas_estuvo = calcular_horas(hora_ingreso, hora_salida)
            cobro = calcular_cobro(horas_estuvo)
 
            print(f"Patente: {patente}, Horas estacionado: {horas_estuvo}, Monto a pagar: {formato_clp(cobro)}")
 
            ultima_patente = patente
            ultimo_cobro = cobro
            hay_ultima_boleta = True
            ultima_boleta_descontada = False
 
            monto_total_turno += cobro
            contador_vehiculos += 1
 
        elif opcion == 2:
            if hay_ultima_boleta == False:
                print("No hay boletas para aplicar descuento.")
                continue
 
            if ultima_boleta_descontada == True:
                print("Esta boleta ya tiene un descuento aplicado.")
                continue
 
            try:
                porcentaje = int(input("Ingrese porcentaje de descuento (1-50): "))
            except ValueError:
                print("El porcentaje debe ser un numero entero")
                continue
 
            if porcentaje < 1 or porcentaje > 50:
                print("El porcentaje debe estar entre 1 y 50")
                continue
 
            monto_original = ultimo_cobro
            descuento = ultimo_cobro * porcentaje
            descuento = descuento / 100
            nuevo_cobro = ultimo_cobro - descuento
 
            monto_total_turno = monto_total_turno - descuento
            ultimo_cobro = nuevo_cobro
            ultima_boleta_descontada = True
 
            print(f"Monto original: {formato_clp(monto_original)}, Monto final con descuento: {formato_clp(nuevo_cobro)}")
 
        elif opcion == 3:
            print(f"Cantidad de vehiculos atendidos: {contador_vehiculos}")
            print(f"Monto total recaudado: {(monto_total_turno):,.0f}")
            if contador_vehiculos == 0:
                print("Aun no hay vehiculos estacionados.")
            else:
                promedio = monto_total_turno / contador_vehiculos
                print(f"Promedio cobrado por vehiculo: {(promedio):,.0f}")
 
        elif opcion == 4:
            print(f"Turno cerrado. Total recaudado: {(monto_total_turno):,.0f}")
            break
 
        else:
            print("Opcion no valida")
 
main()