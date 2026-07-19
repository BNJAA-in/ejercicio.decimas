def validar_nombre(nombre):
    if nombre.strip() != "":
        return True
    return False
def validar_material(material):
    if material.strip().upper() in ('PAPEL','PLASTICO','VIDRIO','METAL'):
        return True
    return False
def validar_peso(peso):
    if peso > 0:
        return True
    return False
precios = {
    'PAPEL': 120,
    'PLASTICO': 200,
    'VIDRIO': 80,
    'METAL': 450,
}

def calculo():
    material = input("ingrese el material (papel, plastico, vidrio o metal: ").upper()
    if validar_material(material) == False:
        print(f"este material: {material} no esta registrado ")
        return
    
    nombre = input("ingrese el nombre del vecino que entrega el material: ").lower()
    if validar_nombre(nombre) == False:
        print(f"El nombre no puede contener espacios en blanco o vacio")
        return
    
    try:
        peso = float(input("ingrese el peso en KG: "))
    except ValueError:
        print("solo numeros decimales")
        return
    else:
        if validar_peso(peso) == False:
            print("el peso debe ser mayor a 0")
            return
        
    subtotal = precios[material] * peso

    
    if peso >= 50:
        bonificacion = 0.15
    elif peso >20 and peso < 50:
        bonificacion = 0.08
    else:
        bonificacion = 0
    monto_bonificacion = subtotal * bonificacion
    total_final = subtotal + monto_bonificacion

    print(f"Nombre del vecino: {nombre}")
    print(f"Tipo de material: {material}")
    print(f"Peso entregado: {peso} kg")
    print(f"Subtotal sin bonificacion: {(subtotal):,.0f}")
    print(f"Porcentaje de bonificacion aplicado: {(bonificacion * 100)}%")
    print(f"Monto de la bonificacion: {(monto_bonificacion):,.0f}")
    print(f"Total final a pagar: {(total_final):,.0f}")
calculo()