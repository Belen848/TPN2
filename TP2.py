#TRABAJO PRACTICO NUMERO 2

#Ejercicio 1
print("Mi primer codigo en Python")

#Ejercicio 2
print (" A B C \n D E F \n G H I ")

#Ejercicio 3
#print("Que estas estudiando?")
#carrera = input()
#print ("La persona esta estudiando "+ carrera)

#Ejercicio 4
print("Donde vives?")
pais = input()
print ("La persona vive en "+ pais)

#Ejercicio 5
nombre = "David Bowman"
edad = 51



#Ejercicio 6
nombre = "Julia"
apellido= "Roberts"
nombrecompleto = nombre + " " + apellido
print (nombrecompleto)

#Ejercicio 7

materia = "Ingenieria del conocimiento"
frase = "Estas estudiando " 
print(frase + " "+ materia)




#Ejercicio 8
num1 = "35"
num1= int(num1)
print(type(num1))
print (num1)


#Ejercicio 9
nombreasociado = "Ana"
numeroasociado = 12345
print("Estimada " + nombreasociado + " su numero de asociado es: " + str(numeroasociado))


#Ejercicio 10
num1 = 874
num2 = 27
resultado = num1 // num2
print ("El cociente es ", resultado)




#Ejercicio 11
redondear = 10.676767
print(round(redondear))




#Ejercicio 12
productos = [("laptop",1200,5),("mouse",25,50),("teclado",100,30)]
def productomascaro(listaproductos):
    return max(listaproductos, key=lambda producto: producto[1])
mascaro = productomascaro(productos)
print("El producto mas caro es: ", mascaro[0]," con un precio de ", mascaro[1])



#Ejercicio 13

estudiantes = {
    101: {"nombre": "Ana", "edad": 16, "calificaciones": {"matemáticas": 85, "ciencias": 90}},
    102: {"nombre": "Luis", "edad": 17, "calificaciones": {"matemáticas": 78, "ciencias": 88}}
}
def promedio_estudiante(registro, matricula):
    if matricula in registro:
        calificaciones = registro[matricula]["calificaciones"].values()
        promedio = sum(calificaciones) / len(calificaciones)
        return promedio
    else:
        return None
matricula = 101
prom = promedio_estudiante(estudiantes, matricula)

if prom is not None:
    print(f"El promedio de {estudiantes[matricula]['nombre']} es: {prom}")
else:
    print("Número de matrícula no encontrado.")

#Ejercicio 14
temperaturas = [22.5, 23.0, 21.0, 19.5, 25.0, 26.5, 24.0]
def analizar_temperaturas(datos):
    media = sum(datos) / len(datos)
    maxima = max(datos)
    minima = min(datos)
    return media, maxima, minima
media, maxima, minima = analizar_temperaturas(temperaturas)
print("Temperatura media:", media)
print("Temperatura máxima:", maxima)
print("Temperatura mínima:", minima)



#Ejercicio 15

def calcular_promedio(*notas):
    if len(notas) == 0:
        return 0
    return sum(notas) / len(notas)

promedio = calcular_promedio(85, 90, 78, 92)
print("Promedio de notas:", promedio)

#Ejercicio 16
def crear_perfil(**datos_usuario):
    return datos_usuario

perfil = crear_perfil(nombre="Luis", edad=25, email="juan@mail.com", ciudad="Mendoza")
print("Perfil de usuario:", perfil)

#Ejercicio 17
def empleados_con_salario_mayor_a(dic_empleados, salario_minimo):
    return {id_emp: info for id_emp, info in dic_empleados.items() if info[2] > salario_minimo}

empleados = {
    1: ("Ana", 30, 3000),
    2: ("Luis", 25, 2500),
    3: ("María", 35, 4000)
}

empleados_altos = empleados_con_salario_mayor_a(empleados, 3000)
print("Empleados con salario mayor a 3000:", empleados_altos)


#Ejercicio 18
def procesar_ventas(ventas):
    total = sum(ventas)
    promedio = total / len(ventas) if ventas else 0
    return total, promedio

ventas_diarias = [200, 450, 300, 400, 350, 500, 600]
total_ventas, promedio_ventas = procesar_ventas(ventas_diarias)
print("Total de ventas:", total_ventas, "Promedio por día:", promedio_ventas)

#Ejercicio 19
def analizar_resultados(resultados):
    goles_anotados = sum(g[0] for g in resultados.values())
    goles_recibidos = sum(g[1] for g in resultados.values())
    return goles_anotados, goles_recibidos

resultados = {
    "Equipo A": (3, 2),
    "Equipo B": (1, 1),
    "Equipo C": (4, 0)
}

goles_a, goles_r = analizar_resultados(resultados)
print("Goles anotados:", goles_a, "Goles recibidos:", goles_r)


#Ejercicio 20
def configurar_app(**config):
    return config

config_app = configurar_app(modo_oscuro=True, idioma="es", notificaciones=False)
print("Configuración de la app:", config_app)




#Ejercicio 21 
def ordenar_puntuaciones(lista):
    return sorted(lista, key=lambda x: x[1], reverse=True)

puntuaciones = [("Ana", 85), ("Luis", 90), ("María", 78)]
print("Lista ordenada:", ordenar_puntuaciones(puntuaciones))


#Ejercicio 22 
def calcular_precios(paquetes):
    return {destino: precio * dias for destino, precio, dias in paquetes}

paquetes = [("Paris", 200, 5), ("Roma", 150, 4), ("Londres", 180, 3)]
print("Destinos:", calcular_precios(paquetes))


#Ejercicio 23 
def actualizar_inventario_array(inventario, ventas):
    return [inv - v for inv, v in zip(inventario, ventas)]

inventario = [50, 30, 20, 10]
ventas = [5, 10, 5, 2]
print(" Inventario actualizado:", actualizar_inventario_array(inventario, ventas))


#Ejercicio 24 
def organizar_eventos(*eventos):
    for i, evento in enumerate(eventos, start=1):
        print(f"{i}. {evento}")

print("Inventario actualizado")
organizar_eventos("Concierto", "Exposición de arte", "Conferencia")


#Ejercicio 25
def analizar_finanzas(**movimientos):
    return sum(movimientos.values())

print("Analisis financiero:", analizar_finanzas(sueldo=2000, renta=-800, transporte=-150, comida=-300, freelance=500))


#Ejercicio 26 
def registro_empleado(nombre, edad, salario, **otros):
    return {"nombre": nombre, "edad": edad, "salario": salario, **otros}

print("Empleado", registro_empleado("Ana", 30, 3000, direccion="Calle Falsa 123", telefono="123456789"))


#Ejercicio 27 
def estadisticas_ventas(ventas):
    return {
        "total": sum(ventas),
        "promedio": sum(ventas) / len(ventas),
        "maximo": max(ventas)
    }

ventas_mensuales = [2000, 2500, 3000, 2800, 3500, 4000, 4200, 3800, 3600, 3900, 4100, 4500]
print("Estadistica del mes:", estadisticas_ventas(ventas_mensuales))


#Ejercicio 28 
def libros_modernos(biblioteca):
    return [titulo for titulo, info in biblioteca.items() if info["año"] > 2000]

biblioteca = {
    "El señor de los anillos": {"autor": "J.R.R. Tolkien", "año": 1954, "género": "Fantasía"},
    "Cien años de soledad": {"autor": "Gabriel García Márquez", "año": 1967, "género": "Realismo mágico"},
    "El código Da Vinci": {"autor": "Dan Brown", "año": 2003, "género": "Suspenso"}
}
print("Libros publicados luego del 2000:", libros_modernos(biblioteca))


#Ejercicio 29 
def promedios_notas(lista):
    return {nombre: sum(notas) / len(notas) for nombre, notas in lista}

notas_estudiantes = [("Ana", [85, 90, 78]), ("Luis", [88, 92, 80]), ("María", [75, 85, 70])]
print("Promedio notas:", promedios_notas(notas_estudiantes))


#Ejercicio 30 
def configurar_perfiles(usuarios, **config):
    return {usuario: list(config.items()) for usuario in usuarios}

usuarios = ["Ana", "Luis", "María"]
print("Configuracion:", configurar_perfiles(usuarios, idioma="es", modo_oscuro=True, notificaciones=False))


#Ejercicio 31
def publicar(usuario, texto, etiquetas=None, **opciones):
    return {"usuario": usuario, "texto": texto, "etiquetas": etiquetas or [], **opciones}

print("Post:", publicar("Juan", "Mi primer post!", etiquetas=["#hola", "#primerPost"], visibilidad="publica", likes=100))


#Ejercicio 32
def simular_ventas(*ventas):
    return sum(cantidad * precio for _, cantidad, precio in ventas)

print("Total ingresos:", simular_ventas(("Producto A", 10, 15.0), ("Producto B", 5, 25.0), ("Producto C", 3, 50.0)))


#Ejercicio 33
def nueva_reserva(reservas, fecha, huesped, habitacion, precio):
    if fecha not in reservas:
        reservas[fecha] = []
    for r in reservas[fecha]:
        if r[1] == habitacion:
            return "Habitación no disponible"
    reservas[fecha].append((huesped, habitacion, precio))
    return reservas

reservas = {
    "2024-08-15": [("Juan", 101, 150), ("Ana", 102, 180)],
    "2024-08-16": [("Luis", 101, 150)]
}
print("Reserva:", nueva_reserva(reservas, "2024-08-15", "Pedro", 103, 200))


#Ejercicio 34 
def analizar_encuestas(encuestas):
    return {pregunta: {resp: respuestas.count(resp) for resp in set(respuestas)} for pregunta, respuestas in encuestas.items()}

encuestas = {
    "¿Cómo califica el servicio?": [5, 4, 5, 3, 5, 4],
    "¿Recomendaría nuestro producto?": [1, 1, 0, 1, 1, 0]
}
print("Encuestas:", analizar_encuestas(encuestas))


#Ejercicio 35
def rutas_validas(rutas, distancias_max):
    return [ruta for ruta, max_dist in zip(rutas, distancias_max) if ruta[2] <= max_dist]

rutas = [("Madrid", "Barcelona", 620), ("Madrid", "Valencia", 350), ("Barcelona", "Valencia", 350)]
distancias_max = [600, 400, 500]
print("Rutas disponibles:", rutas_validas(rutas, distancias_max))


#Ejercicio 36 
def actualizar_inventario(inventario, tienda, **productos):
    if tienda not in inventario:
        inventario[tienda] = {}
    for prod, cant in productos.items():
        inventario[tienda][prod] = inventario[tienda].get(prod, 0) + cant
    return inventario

inventario = {"Tienda A": {"producto_1": 50, "producto_2": 30}, "Tienda B": {"producto_1": 20, "producto_2": 40}}
print("Inventario y tienda:", actualizar_inventario(inventario, "Tienda A", producto_1=10, producto_2=-5))


#Ejercicio 37 
def tendencias_populares(hashtags, tendencias, minimo=100):
    return [tag for tag, freq in tendencias if freq > minimo and tag in hashtags]

hashtags = ["#verano", "#moda", "#viajes", "#verano", "#moda", "#tecnologia"]
tendencias = [("#verano", 120), ("#moda", 80), ("#tecnologia", 150)]
print("contador tendencias:", tendencias_populares(hashtags, tendencias))


#Ejercicio 38 
def actualizar_suscripcion(suscripciones, usuario, suscripcion, **opciones):
    if usuario not in suscripciones:
        suscripciones[usuario] = []
    suscripciones[usuario].append(suscripcion)
    return {"suscripciones": suscripciones, "opciones": opciones}

suscripciones = {"Jose": ["mensual", "anual"], "Ana": ["mensual"]}
print("Suscripcion:", actualizar_suscripcion(suscripciones, usuario="Luis", suscripcion="mensual", auto_renovacion=True))


#Ejercicio 39 
def simular_mercado(precios, operaciones):
    capital = 0
    acciones = 0
    for op, dia in operaciones:
        if op == "compra":
            acciones += 1
            capital -= precios[dia]
        elif op == "venta" and acciones > 0:
            acciones -= 1
            capital += precios[dia]
    return capital

precios_diarios = [100, 105, 102, 110, 108]
operaciones = [("compra", 0), ("venta", 3), ("compra", 2), ("venta", 4)]
print("Resumen mercado de acciones:", simular_mercado(precios_diarios, operaciones))


#Ejercicio 40 
def ranking_estudiantes(estudiantes):
    promedios = {}
    for id_est, materias in estudiantes.items():
        notas = [n for calif in materias.values() for n in calif]
        promedios[id_est] = sum(notas) / len(notas)
    return sorted(promedios.items(), key=lambda x: x[1], reverse=True)

estudiantes = {
    101: {"matemáticas": [85, 90, 78], "ciencias": [88, 85, 80]},
    102: {"matemáticas": [92, 88, 84], "ciencias": [75, 80, 85]},
    103: {"matemáticas": [78, 85, 88], "ciencias": [90, 95, 92]}
}
print("Ranking:", ranking_estudiantes(estudiantes))
