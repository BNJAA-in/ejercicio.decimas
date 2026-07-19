CARACTERES_VALIDOS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
DIGITOS = "0123456789"
 
def validar_vacio(rut):
    if rut.strip() == "":
        return False
    return True
 
def validar_largo(rut):
    if len(rut) >= 8 and len(rut) <= 9:
        return True
    return False
 
def tiene_caracteres_prohibidos(rut):
    contador = 0
    for caracter in rut:
        if caracter not in CARACTERES_VALIDOS:
            contador += 1
    if contador > 0:
        return True
    return False
 
def primeros_son_numericos(rut):
    largo = len(rut)
    posicion = 0
    contador_invalidos = 0
    for caracter in rut:
        posicion += 1
        if posicion < largo:
            if caracter not in DIGITOS:
                contador_invalidos += 1
    if contador_invalidos > 0:
        return False
    return True
 
def ultimo_caracter_valido(rut):
    largo = len(rut)
    posicion = 0
    ultimo = ""
    for caracter in rut:
        posicion += 1
        if posicion == largo:
            ultimo = caracter
    if ultimo in DIGITOS or ultimo.upper() == "K":
        return True
    return False
 
def main():
    while True:
        rut = input("Ingrese su RUT (sin puntos ni guion): ").strip()
 
        if validar_vacio(rut) == False:
            print("El RUT no puede estar vacio. Intenta de nuevo.")
            continue
 
        if validar_largo(rut) == False:
            print(f"El RUT debe tener entre 8 y 9 caracteres. Ingresaste {len(rut)} caracteres.")
            continue
 
        if tiene_caracteres_prohibidos(rut) == True:
            print("El RUT no puede contener puntos, guiones, espacios ni simbolos.")
            continue
 
        if primeros_son_numericos(rut) == False:
            print("Los primeros caracteres del RUT deben ser solo digitos numericos.")
            continue
 
        if ultimo_caracter_valido(rut) == False:
            print("El ultimo caracter debe ser un digito o la letra K.")
            continue
 
        break
 
    largo = len(rut)
    posicion = 0
    numero = ""
    dv = ""
    for caracter in rut:
        posicion += 1
        if posicion == largo:
            dv = caracter.upper()
        else:
            numero = numero + caracter
 
    print(f"RUT valido. Numero: {numero}, Digito verificador: {dv}")
 
main()