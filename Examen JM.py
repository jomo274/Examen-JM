
#codigo: ["titulo","genero","duracion_min","clasificacion","idioma","es_3d"]
peliculas = {
    'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
    'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
    'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
    'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
    'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
    'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False],
}
#codigo: ["precio","cupos"]
cartelera = {
    'P101': [5990, 40],
    'P102': [7990, 0],
    'P103': [4990, 25],
    'P104': [6990, 12],
    'P105': [8990, 8],
    'P106': [7490, 3],
}

def  leer_opcion():
    print(" ========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por género")
    print("2. Búsqueda de películas por rango de precio")
    print("3. Actualizar precio de película")
    print("4. Agregar película")
    print("5. Eliminar película")
    print("6. Salir")
    print("=====================================")
    
    try:
        opcion=int(input("Ingrese una opción válida: "))
        
        if opcion>=1 and opcion<=6:
            return opcion
        
    except ValueError:
        print("Error: Debe ingresar un número entero.")
        
  

def busqueda(genero):
    genero_buscado=genero
    total_cupos=0
    for codigo in peliculas:
        if peliculas[codigo][1]==genero_buscado:
            cupo=cartelera[codigo][1]
            total_cupos=total_cupos+cupo
            return total_cupos
            
        else:
            return None
            

def cupos_genero(genero):
    cupos_disponibles=busqueda(genero)
    if cupos_disponibles!= None:
        print(f"El total de cupos disponibles es: {cupos_disponibles}")
    else:
        print("No hay cupos disponibles")    
           

def busqueda_precio(p_min, p_max):
    lista_buscada=[]
    for codigo in cartelera:
        precio_buscado=cartelera[codigo][0]
        cupos_buscados=cartelera[codigo][1]
        
        if p_min <= precio_buscado <=p_max:
            if cupos_buscados != 0:
                titulo_encontrado=peliculas[codigo][0]
                codigo_encontrado=codigo
                encontrado=[f"{titulo_encontrado}--{codigo_encontrado}"]
                lista_buscada.append(encontrado)
                
    if lista_buscada is None:
        print("No hay películas en ese rango de precios.")
    else:
        print("Las películas encontradas son: ",lista_buscada)    
   
    
    
def buscar_codigo(codigo):
    #Recibe los codigos ya en mayusculas
    buscador=[]
    for codi in cartelera:
        if codi.upper() == codigo:
            buscador.append(codigo)
        
        
    if buscador is None:
        return False
    else:
        return True
                    
 
    
    
def actualizar_precio(codigo, nuevo_precio): 
    respuesta="s"
    while respuesta=="s":
        if buscar_codigo(codigo)==True:
            #Aqui retorna True("Existe")
            cartelera[codigo][0]=nuevo_precio   
        else:
            #Aqui retorna False("No Existe")
            print("El código no existe")
    
        pregunta=input("¿Desea actualizar otro precio (s/n)?: ") 
        
        if pregunta.lower() =="n":
            return False

 
"""
En funcion el tiempo, comentare aqui que es necesario hacer la 4.
1 codigo=input("Ingrese código de película: ")
2 titulo=input("Ingrese título: ")
3 genero=input("Ingrese género: ")
4 duración=input("Ingrese duración (minutos): ")
5 clasificación=input("Ingrese clasificación: ")
6 idioma=input("Ingrese idioma: ")
7 es_3d=input("¿Es 3D? (s/n): ")
7 precio=input("Ingrese precio: ")
8 cupos=input("Ingrese cupos: ")

Cada uno necesita una funcion que los valide.
Cuando todo deste validado, la funcion de agregar dara un true o un false segun cada caso.
"""

def validar_codigo(codigo):
    revisador=codigo
    
    if revisador.strip().replace(" ","")=="":
        return False
    else:
        if revisador.strip().replace(" ","") in cartelera or  revisador.strip().replace(" ","") in peliculas:
            return False
        else:
            return True


def validar_titulo(titulo):
    revisador=titulo
    if revisador.strip().replace(" ","")=="":
        return False
    else:
        return True
            
    
def validar_genero(genero):
    revisador=genero
    if revisador.strip().replace(" ","")=="":
        return False
    else:
        return True
            
    
def validar_duración(duración):
    while True:
        try:
            if duración >0:
                return True
            else:
                return False
        
        
        except ValueError:
            print("Debe ingresar valores enteros")
    
def validar_clasificación(clasificación):
    if clasificación =="A" or clasificación =="B" or clasificación =="C":
        return True
    else:
        return False
    
def validar_idioma(idioma):
    revisador=idioma
    if revisador.strip().replace(" ","")=="":
        return False
    else:
        return True
        
def validar_es_3d(es_3d):
    revisador=es_3d
    if revisador.lower()=="s":
        return True
    else:
        return False
    
def validar_precio(precio):
    while True:
        try:
            if precio >0:
                return True
            else:
                return False
        except ValueError:
            print("Debe ingresar valores enteros")
    
def validar_cupos(cupos):
    while True:
        try:
            if cupos >0:
                return True
            else:
                return False
        except ValueError:
            print("Debe ingresar valores enteros")





def agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos):
    if validar_codigo(codigo):
        peliculas[codigo]={titulo,genero,duracion,clasificacion,idioma,es_3d,precio,cupos}
        return True
    else:
        return False
                   



def eliminar_pelicula(codigo):
    eliminador=buscar_codigo(codigo)
    if eliminador:
        del cartelera[codigo]
        del peliculas[codigo]
        return True
    else:
        return False
    
    
    
#"""        
try:
    condi=True
    while condi:
        opcion=leer_opcion()
        if opcion ==1:
            genero=input("Ingrese género a consultar: ").lower()
            cupos_genero(genero)
        elif opcion==2:
            try:
                p_min=int(input("Ingrese precio mínimo: "))
                if p_min >= 0:
                    p_max=int(input("Ingrese precio máximo: "))
                    if p_max >=0 and p_min <=p_max:
                        busqueda_precio(p_min, p_max) 
                        
                    else:
                        print("Debe ingresar valores enteros.")   
                else:
                    print("Debe ingresar valores enteros.")
            except ValueError:
                print("Debe ingresar valores enteros")
        
        
        elif opcion ==3:
            while True:
                codi=input("Ingrese código de película: ")
                codigo=codi.upper()
                try:
                    nuevo_precio=int(input("Ingrese nuevo precio: "))
                    if nuevo_precio >0:
                            if actualizar_precio(codigo,nuevo_precio) ==False:
                                break
                            else:
                                actualizar_precio(codigo,nuevo_precio)

                except ValueError:
                    print("Debe ingresar valores enteros")
             
        elif opcion ==4:
            codigo=input("Ingrese código de película: ")
            if validar_codigo(codigo):
                titulo=input("Ingrese título: ")
                if validar_titulo(titulo):
                    duración=int(input("Ingrese duración (minutos): "))
                    if validar_duración(duración):
                        clas=input("Ingrese clasificación: ")
                        clasificación=clas.upper()
                        if validar_clasificación(clasificación):
                            idioma=input("Ingrese idioma: ")
                            if validar_idioma(idioma):
                                es=input("¿Es 3D? (s/n): ")
                                es_3d=es.lower()
                                if validar_es_3d(es_3d):
                                    precio=int(input("Ingrese precio: "))
                                    if validar_precio(precio):
                                        cupos=int(input("Ingrese cupos: "))
                                        if validar_codigo(cupos):
                                                                                 
                                            if gregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos):
                                                print("Película agregada")
                                            else:
                                                print("El código ya existe")                                    
                                        else:
                                            print("Numero de cupos no valido.") 
                                    else:
                                        print("Precio no valido.")
                                                     
                                else:
                                    print("Respuesta no valida")

                            else:
                                print("Idioma no valido.")      
      
                        else:
                            print("La clasificacion no es valida.")
                              
                    else:
                        print("La duracion no es valida")
          
                else:
                    print("El titulo no es valido")    
     
            else:
                print("El codigo no es valido.")                
  
        elif opcion ==5:
            codi1=input("Ingrese codigo para eliminar: ")
            codigo=codi1.upper()
            if eliminar_pelicula(codigo):
                print("Película eliminada")
                    
            else:
                print("El código no existe")
                
 
                    
        
        elif opcion ==6:
            print("Programa finalizado.")
            condi=False 
        
except Exception as e:
    print("Error: ",e)           
#"""""     