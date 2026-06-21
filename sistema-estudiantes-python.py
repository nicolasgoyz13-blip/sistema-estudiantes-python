import random
estudiantes=[

]
def Ingresarestudiantes():
    estudiante=input("Ingresar Estudiante: ")
    codigo= random.randint(10000,99999)
    estudiantes.append([codigo,estudiante])
    
def Mostarestudiantes():
    if len(estudiantes) == 0:
        print("No hay estudiantes")
    else:
        for estudiante in estudiantes:
            print(estudiante)
def Calcularpromedio():
    nota1 = float(input("Ingrese nota1: "))
    nota2 = float(input("Ingrese nota2: "))
    nota3 = float(input("Ingrese nota3: "))
    nota4 = float(input("Ingrese nota4: "))
    nota5 = float(input("Ingrese nota5: "))
    promedio = (nota1+nota2+nota3+nota4+nota5)/5
    print(promedio)
    buscar = int(input("Ingrese ID de estudiante: "))
    for estudiante in estudiantes:
        if estudiante[0] == buscar:
            estudiante.append(promedio)
            break



while True:
    print("""
          1.Ingresar Estudiantes
          2.Mostrar Estudiantes
          3.Calcular Promedio
          4.Salir""")
    opcion=input("Ingrese Opcion: ")

    
    if opcion =="1":
        Ingresarestudiantes()
    if opcion =="2":
        Mostarestudiantes()
    if opcion =="3":
        Calcularpromedio()

            

