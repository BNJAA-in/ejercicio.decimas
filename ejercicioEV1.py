def validar_titulo(titulo):
   if titulo.strip() != "":
      return True
   return False
def validar_autor(autor):
   if autor.strip() != "":
      return True
   return False
def validar_genero(genero):
   if genero.strip() != "":
      return True
   return False
def validar_pagina(pagina):
   if pagina >0:
      return True
   return False
def validar_categoria(categoria):
   if categoria.strip().upper() in ("A", "J", "I"):
      return True
   return False
def validar_tapadura(tapadura):
   if tapadura.strip().upper() in  ("S", "N"):
      return True
   return False

def validar_precio(precio):
   if precio > 0:
      return True
   return False

def validar_stock(stock):
   if stock >= 0:
      return True
   return False


libros = {
'L001': ['Bosque de Niebla', 'A. Rivas', 'fantasia', 320, 'J', True],
'L002': ['Cuentas Claras', 'M. Soto', 'finanzas', 180, 'A', False],
'L003': ['Pequeno Explorador', 'C. Diaz', 'infantil', 48, 'I', True],
'L004': ['Noche de Versos', 'L. Fuentes', 'poesia', 96, 'A', False],
'L005': ['El Robot Curioso', 'P. Ortega', 'aventura', 140, 'I', True],
'L006': ['Sombras del Puerto', 'R. Vega', 'misterio', 275, 'A', False],
}

inventario = {
'L001': [12990, 8],
'L002': [15990, 0],
'L003': [7990, 15],
'L004': [9990, 4],
'L005': [8990, 10],
'L006': [13990, 3],
}

def menu():
   print("""
========== MENÚ PRINCIPAL ==========
1. Stock por género
2. Búsqueda de libros por rango de precio
3. Actualizar precio de libro
4. Agregar libro
5. Eliminar libro
6. Salir
=====================================
 """)
def leer_opcion():
   try:
       opcion = int(input("ingrese una opcion: "))
   except ValueError:
      print("solo numeros enteros")
   else:
      if opcion >= 1 and opcion <=6:
         return opcion
      else:
         print("la opcion debe estar dentro del parametro 1 y 6")

def stock_genero(libros):
   total_stock = 0
   nombre_genero = input("ingrese el genero del libro: ").lower()
   if validar_genero(nombre_genero) == False:
      print("el nombre no puede contener espacios")
      return
   for codigo in libros: 
      if libros[codigo] [2] == nombre_genero:
         print(f"Nombre del libro: {libros[codigo][0]}")
         total_stock += inventario[codigo] [1]
   print(f"El total es: {total_stock}")

def busqueda_precio(p_min, p_max):
    encontrados = []                      
    for codigo in inventario:
        precio = inventario[codigo][0]
        stock = inventario[codigo][1]
        if precio >= p_min and precio <= p_max and stock != 0:
            titulo = libros[codigo][0]             
            texto = f"{titulo}--{codigo}"
            encontrados.append(texto)          
    if len(encontrados) == 0:
        print("No hay libros en ese rango de precios.")
    else:
        encontrados_ordenados = sorted(encontrados)
        for encontrar in encontrados_ordenados:
            print(encontrar)

def buscar_codigo(codigo):
    if codigo in inventario:
        return True
    return False

def actualizar_precio(codigo, nuevo_precio):
    if buscar_codigo(codigo) == False:
        return False
    inventario[codigo][0] = nuevo_precio
    return True

def opcion_actualizar_precio():
    while True:
        codigo = input("ingrese el codigo del libro: ").strip().upper()

        try:
            nuevo_precio = int(input("ingrese el nuevo precio: "))
        except ValueError:
            print("solo numeros enteros")
            continue

        if validar_precio(nuevo_precio) == False:
            print("el precio debe ser mayor a 0")
            continue

        resultado = actualizar_precio(codigo, nuevo_precio)
        if resultado == True:
            print("Precio actualizado")
        else:
            print("El codigo no existe")

        pregunta = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
        if pregunta != "s":
            break

def agregar_libro(codigo, titulo, autor, genero, paginas, categoria, tapa_dura, precio, stock):
    if codigo in libros or codigo in inventario:
        return False
    libros[codigo] = [titulo, autor, genero, paginas, categoria, tapa_dura]
    inventario[codigo] = [precio, stock]
    return True
 
def validar_codigo_nuevo(codigo):
    if codigo.strip() == "":
        return False
    if codigo in libros or codigo in inventario:
        return False
    return True

def opcion_agregar_libro():
    codigo = input("ingrese el codigo: ").strip().upper()
    if validar_codigo_nuevo(codigo) == False:
        print("codigo invalido o ya existente")
        return
 
    titulo = input("ingrese el titulo: ").strip()
    if validar_titulo(titulo) == False:
        print("titulo invalido")
        return
 
    autor = input("ingrese el autor: ").strip()
    if validar_autor(autor) == False:
        print("autor invalido")
        return
 
    genero = input("ingrese el genero: ").strip().lower()
    if validar_genero(genero) == False:
        print("genero invalido")
        return
 
    try:
        paginas = int(input("ingrese las paginas: "))
    except ValueError:
        print("las paginas deben ser un numero entero")
        return
    if validar_pagina(paginas) == False:
        print("las paginas deben ser mayor a 0")
        return
 
    categoria = input("ingrese categoria (I/J/A): ").strip().upper()
    if validar_categoria(categoria) == False:
        print("categoria invalida")
        return
 
    tapa_input = input("¿tapa dura? (s/n): ").strip().lower()
    if validar_tapadura(tapa_input) == False:
        print("respuesta invalida")
        return
    tapa_dura = tapa_input == "s"
 
    try:
        precio = int(input("ingrese el precio: "))
    except ValueError:
        print("el precio debe ser un numero entero")
        return
    if validar_precio(precio) == False:
        print("el precio debe ser mayor a 0")
        return
 
    try:
        stock = int(input("ingrese el stock: "))
    except ValueError:
        print("el stock debe ser un numero entero")
        return
    if validar_stock(stock) == False:
        print("el stock debe ser mayor o igual a 0")
        return
 
    resultado = agregar_libro(codigo, titulo, autor, genero, paginas, categoria, tapa_dura, precio, stock)
    if resultado == True:
        print("Libro agregado")
    else:
        print("El codigo ya existe")

def eliminar_libro(codigo):
    if buscar_codigo(codigo) == False:
        return False
    libros.pop(codigo)
    inventario.pop(codigo)
    return True
 
def opcion_eliminar_libro():
    codigo = input("ingrese el codigo del libro: ").strip().upper()
    resultado = eliminar_libro(codigo)
    if resultado == True:
        print("Libro eliminado")
    else:
        print("El codigo no existe")
 
def main():
    while True:
        menu()
        op = leer_opcion()
        match op:
            case 1:
                stock_genero(libros)
            case 2:
                while True:
                    try:
                        precio_min = int(input("Ingrese precio minimo: "))
                        precio_max = int(input("Ingrese precio maximo: "))
                    except ValueError:
                        print("Debe ingresar valores enteros")
                        continue
                    else:
                        if precio_min < 0 or precio_max < 0 or precio_min > precio_max:
                            print("Los precios deben ser mayores o iguales a 0 y el minimo no puede ser mayor al maximo")
                            continue
                        break
                busqueda_precio(precio_min, precio_max)
            case 3:
                opcion_actualizar_precio()
            case 4:
                opcion_agregar_libro()
            case 5:
                opcion_eliminar_libro()
            case 6:
                print("Programa finalizado.")
                break
 

main()
         
