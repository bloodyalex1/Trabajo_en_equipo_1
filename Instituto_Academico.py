import colorama
from colorama import Fore as fr
from colorama import Style
import time

# text = '\nBienvenido a nuestro \n Institto Academico...'
#for c in text:
#   print(fr.MAGENTA + Style.BRIGHT + c, end='', flush=True)
#  time.sleep(0.06)
# print(Style.RESET_ALL)

close_numbers = 'Solo se permiten los numeros mostrados..\nIntentemoslo otra vez...\n' #Variable para el = Except ValueError
program_close = 'Saliendo....\n' #Variable para regresar o salir del menu
save = ' Tu informacion se ha guardado exitosa mente..\n' #Variable para el guardado de x cosas
list_students = [] #Lista para el almacenamiento de estudiantes
subject_list = []# lista para el almacenamiento de materias
student_subject_liss = []#lista para almacenar las materias de los estudiantes....
# Se almacenan las notas

while True:
    try:                                          # Esta esta lista
        ask = int(input(f'Escoge tu opcion: \n 1. Gestion de Estudiantes \n 2. Gestion de materias \n 3. Asignaciones(Estudiante <-> Materia) \n 4. Notas y Calificaciones \n 5. Reportes y Estadisticas \n 6. Salir \n Tu respuesta es: '))
        if ask < 1 or ask > 6:
            print(close_numbers)
            continue
        elif ask == 6:
            print(program_close)
            break
        elif ask == 1:
            back_to_menu2 = False #Variable falsa para que se pueda romper
            while True:
                try:
                    ask2 = int(input(f'\nEscoge tu opcion: \n 1. Registrar Estudiante \n 2. Ver todos los estudiantes \n 3. Consultar un estudiante en especifico \n 4. Eliminar Estudiante \n 5. Volver al menu \n Tu respuesta es: '))
                    if ask2 < 1 or ask2 > 5:
                        print(close_numbers)
                        continue
                    elif ask2 == 5:
                        print(program_close)
                        break
                    elif ask2 == 1:
                        while True:
                            name = input(f' Agregando: \n Dame el nombre completo del estudiante: ').lower()
                            try:
                                age = int(input(f' Dame la edad del estudiante {name}: '))
                                if  age < 1:
                                    print(f'Error... El estudiante {name} no puede tener {age}')
                                    continue
                                while True:
                                    try:
                                        document = int(input(f' Dame el documento del estudiante: '))
                                        if document < 0:
                                            print(f'\nEl documento no puede ser negativo..\nIntentemoslo otra vez...\n')
                                            continue
                                        dicc_students = { # Diccionario de estudiante
                                            'name' : name,
                                            'age' : age,
                                            'document' : document,
                                            'grades':[] # Se almacenan las notas
                                        }
                                        list_students.append(dicc_students)
                                        print(save)
                                        back_to_menu2 = True #Se convierte la variable falsa a verdadera despues de agregar la informacion(agregra break)
                                        break
                                    except ValueError:
                                        print(close_numbers)
                                if  back_to_menu2: # Utilizar if con la variable (True and False) con su break una linea anterior del except ValuerError
                                    break
                            except ValueError:
                                print(close_numbers)
                    elif ask2 == 2:
                        if not list_students:
                            print(f'No hay estudiantes registrados...\n')
                            continue
                        print(f'\n Estos son todos los estudiantes registrados: \n')
                        print('*'*25)
                        for i, inv in enumerate(list_students,start=1):
                            print(f'{i}) \n -Nombre: {inv['name']} \n -Edad: {inv['age']} \n -Documento: {inv['document']} \n')
                            print('*'*25)
                    elif ask2 == 3:
                        look_students = int(input(f' Buscar estudiante: \n Dame el ID del estudiante: '))
                        if not list_students:
                            print(f'El estudiante {look_students} no se encuntra...\n')
                        print('\n')
                        print('*'*20)
                        for d in list_students:
                            if d ['document'] == look_students:
                                print(f'El estudiante se ha encontrado...\n -Estudiante: {d["name"]} \n -Edad: {d["age"]} \n -Documento: {d['document']}')
                                print('*'*20)
                    elif ask2 == 4:
                        if not list_students:
                            print(f'No hay estudiantes registrados...\n')
                            continue
                        delete_students = input(f'Borrar estudiante: \n -Dame el nombre del estudiante para borrar: ')
                        print('*'*20)
                        for i, inv in enumerate(list_students):
                            if inv['name'] == delete_students:
                                list_students.pop(i)
                                print(f' El estudiante {delete_students} se ha borrado....\n')
                                print('*'*20)
                            else:
                                print(f'El estudiante no esta registrado...\n')
                except ValueError:
                    print(close_numbers)
        elif ask == 2:
            while True:
                try:
                    ask3 = int(input(f'\n Escoge tu opcion: \n 1. Registrar nuevas materia \n 2. Listar materias \n 3. Consultar materia \n 4. Eliminar materia \n 5. Regresar al menu \n Tu respuesta es: '))
                    if ask3 < 1 or ask3 > 5:
                        print(close_numbers)
                        continue
                    elif ask3 == 5:
                        print(program_close)
                        break
                    elif ask3 == 1:
                        back_to_menu3 = False
                        while True:
                            try:
                                subject_code = int(input(f'\nRegistrando materia: \n Dame el codigo de la materia: '))
                                if subject_code < 0:
                                    print(f'Error....\n El codigo no puede ser negativo..')
                                    continue
                                while True:
                                    subject_name = input(f' Dime el nombre de tu materia: ')
                                    subject_dicc = {
                                        'subject_code' : subject_code,
                                        'subject_name' : subject_name
                                    }
                                    subject_list.append(subject_dicc)
                                    print(save)
                                    back_to_menu3 = True
                                    break
                                if back_to_menu3:
                                    break
                            except ValueError:
                                print(f'Solo se permiten numeros')
                    elif ask3 == 2:
                        print(f'Estas son las materias guardadas: \n')
                        if not subject_list:
                            print(f'No hay materias registradas...\n')
                        print('*'*20)
                        for i, inv in enumerate(subject_list,start=1):
                            print(f"{i}) \n -Codigo de la materia: {inv['subject_code']} \n -Nombre de la materia: {inv['subject_name']}")
                            print('*'*20)
                    elif ask3 == 3:
                        look_subject = int(input(f'\n Buscando materia..\n Dame el codigo de la meteria que deceas buscar: '))
                        if look_subject < 0:
                            print(f'No pueden haber numeros negativos...\n')
                        if not subject_list:
                            print(f'El codigo {look_subject} no se encuntra...\n')
                            continue
                        print()
                        print('*'*20)
                        for s in subject_list:
                            if s ['subject_code'] == look_subject:
                                print(f'La materia se ha encontrado...\n -EL codigo: {s["subject_code"]} \n -Nombre: {s["subject_name"]}')
                                print('*'*20)
                    elif ask3 == 4:
                        if not subject_list:
                            print(f'No hay materias registradas....\n')
                            continue
                        subject_delete = input(f'Borrar materia: \n Dame el nombre de la materia: ')
                        print('*'*20)
                        for i, inv in enumerate(subject_list):
                            if inv['subject_name'] == subject_delete:
                                subject_list.pop(i)
                                print(f'La materia {subject_delete} Se ha borrado...\n')
                                print('*'*20)
                except ValueError:
                        print(close_numbers)
        elif ask == 3:
            while True:
                try:
                    ask4 = int(input(f'\n Escoge tu opcion: \n 1. Asignar materias a estudiantes \n 2. Ver materias de estudiante \n 3. Ver estudiantes por materia \n 4. Quitar materia a un estudiante \n 5. Volver al menu(principal) \n Tu respuesta es: '))
                    if ask4 < 1 or ask4 > 5:
                        print(close_numbers)
                        continue
                    elif ask4 == 5:
                        print(program_close)
                        break
                    elif ask4 == 1:
                        back_to_menu4 = False
                        while True:
                            try:
                                if not list_students:
                                    print("\nNo hay estudiantes registrados...\n")
                                    break
                                if not subject_list:
                                    print("\nNo hay materias registradas...\n")
                                    break
                                print("\n===== ESTUDIANTES REGISTRADOS =====")
                                for i, st in enumerate(list_students, start=1):
                                    print(f"{i}) Nombre: {st['name']} - Documento: {st['document']}")
                                print("*"*30)
                                student_id = int(input("Dame el DOCUMENTO del estudiante para asignarle una materia: "))
                                selected_student = None
                                for st in list_students:
                                    if st["document"] == student_id:
                                        selected_student = st
                                        break
                                if selected_student is None:
                                    print("\n Ese estudiante no existe.\n")
                                    continue
                                print("\n===== MATERIAS REGISTRADAS =====")
                                for i, sb in enumerate(subject_list, start=1):
                                    print(f"{i}) Código: {sb['subject_code']} - Nombre: {sb['subject_name']}")
                                print("*"*30)
                                subject_id = int(input("Dame el CODIGO de la materia a asignar: "))
                                selected_subject = None
                                for sb in subject_list:
                                    if sb["subject_code"] == subject_id:
                                        selected_subject = sb
                                        break
                                if selected_subject is None:
                                    print("\n Esa materia no existe.\n")
                                    continue
                                student_subject_liss.append({
                                    "student_name": selected_student["name"],
                                    "student_document": selected_student["document"],
                                    "subject_code": selected_subject["subject_code"],
                                    "subject_name": selected_subject["subject_name"]
                                })
                                print("\n Materia asignada exitosamente.\n")
                                break
                            except ValueError:
                                print("Solo se permiten números...")
                    elif ask4 == 2:
                        if not student_subject_liss:
                            print(">>> No hay materias asignadas <<<")
                            continue
                        print("=== Estudiantes asignados ===")
                        for st in list_students:
                            print(f"- Nombre: {st['name']}\n - Documento: {st['document']}\n")
                        print("*"*30)
                        try:
                            doc = int(input("Ingresa el documento del estudiantes que deseas consultar: "))
                        except ValueError:
                            print("Se debe de ingresar el documento del estudiantes...")
                            continue

                        selected_student = next((st for st in list_students if st ["document"] == doc), None)

                        if selected_student is None:
                            print("Estudiantes no existe")
                            continue

                        subjects = [item["subject_name"]for item in student_subject_liss if item["student_document"] == doc]
                        codes = [str(item["subject_code"]) for item in student_subject_liss if item["student_document"] == doc]

                        if not subjects:
                            print(f"El estudiante{selected_student['name']} No tiene materias asignadas aun")
                        else:
                            print(f"=== El estudiantes {selected_student['name']} ===")
                            print(f"Materias: {','.join(subjects)}")
                            print(f"Codigo de las materias {','.join(codes)}")
                            print(f"Documento del estudiante: {doc}")
                            print("="*30)

                    elif ask4 == 3:
                        while True:
                            if not subject_list:
                                print("No hay materias agregadas")
                                continue
                            print("=== Estas son las materias que se tienen registradas ===")
                            for i, stj in enumerate(subject_list, start=1):
                                print(f" {i}) - {stj["subject_code"]} - {stj['subject_name']}")
                            print("="*40)
                            try:
                                subject_consult = int(input("Ingresa el CÓDIGO de la materia: "))
                            except ValueError:
                                print("Solo se permiten números")
                                continue

                            subject = None
                            for sb in subject_list:
                                if sb["subject_code"] == subject_consult:
                                    subject = sb
                                    break

                            if subject is None:
                                print("Ese código no pertenece a ninguna materia registrada.")
                                continue

                            subject_code = subject["subject_code"]
                            
                            students_asig_list  = []
                            for asignacion in student_subject_liss:
                                if asignacion["subject_code"] == subject_code:
                                    students_asig_list.append({
                                    "student_name": asignacion["student_name"],
                                    "student_document": asignacion["student_document"]
                                })
                            print(f"Estudiantes asignados a las materias {subject_code} - {subject['subject_name']} ==")
                            print(f"total {len(students_asig_list)} Estudiantes\n") 

                            if not students_asig_list:
                                print("No hay estudiantes asignados a esa materia")
                                continue
                            else:
                                for est in students_asig_list:
                                    print(f"- {est['student_name']} Documento: {est['student_document']}")
                                print("="*45)
                                break
                    elif ask4 == 4:
                        if not subject_list:
                            print(f'No hay materias registradas....\n')
                            continue
                        students_asig_list_delete = input(f'Borrar materia: \n Dame el nombre de la materia: ')
                        print('*'*20)
                        for i, inv in enumerate(subject_list):
                            if inv['subject_name'] == students_asig_list_delete:
                                subject_list.pop(i)
                                print(f'La materia {students_asig_list_delete} Se ha borrado...\n')
                                print("*"*20)
                except ValueError:
                    print(close_numbers)
        elif ask == 4:
            while True:    
                try:
                    ask5 = int(input("\nEscoje tu opcion\n 1. Registrar nota para un estudiante\n 2. Ver notas por materia\n 3. Ver promedio de un estudiante\n 4. Eliminar una nota\n 5. Volver al menu principal\n \n Seleciona una opcion: "))
                    if ask5 <1 or ask5 > 5:
                        print(close_numbers)
                        continue
                    elif ask5 == 5:
                        print(program_close)
                        break

                    elif ask5 == 1:
                        while True:
                            try:
                                if not subject_list:
                                    print("No hay materias registradas")
                                    break
                                if not list_students:
                                    print("\n No hay estudiante registado")
                                    break

                                id_subject = int(input("ingresa el CODIGO de la materia: "))

                                subject1 = None
                                for m in subject_list:
                                    if m["subject_code"] == id_subject:
                                        subject1 = m
                                        break

                                if not subject1:
                                    print("No existe una materia con ese codigo")
                                    continue
                                doc = int(input("Ingresa el documento del estudiante: "))

                                student1 = None
                                for s in list_students:
                                    if s["document"] == doc:
                                        student1 = s
                                        break

                                if student1 is None:
                                    print("Estudiante no encontrado..")
                                    break
                                try:
                                    percentage = float(input("Porcentaje %: "))
                                    note = float(input("Clasificacion: "))
                                except ValueError:
                                    print("Solo se pueden numeros...")
                                    continue
                                student1["grades"].append({
                                    "subject_code": id_subject,
                                    "percentage": percentage,
                                    "note":note
                                })
                                print("Notas registradas correctamente")
                                break
                            except ValueError:
                                print("Solo se permiten numeros...")
                    elif ask5 == 2:
                        if not list_students:
                            print("Estudiante no registrado")
                            continue
                        id_subject = int(input("Ingresa el código de la materia: "))
                        looking = False   
                        for est in list_students:  
                            for note in est["grades"]:
                                if "subject_code" not in note:
                                    continue
                                if note["subject_code"] == id_subject: 
                                    print(f"\nEstudiante: {est["name"]}  Documento: {est["document"]}")
                                    print(f" Porcentaje: {note["percentage"]}%")
                                    print(f" Nota: {note["note"]}\n")
                                    looking = True
                        if not looking:
                            print("\nNo hay notas registradas para esa materia.\n")
                            
                    elif ask5 == 3:
                        if not list_students:
                            print("No hay estudiantes registrados")
                            continue
                        doc = int(input("Ingresa el documento del estudiante: "))
                        student_found = None
                        for st in list_students:
                            if st["document"] == doc:
                                student_found = st
                                break
                        if not student_found:
                            print("No hay ninguna estudiante asociado a ese documento...")
                            break
                        if not student_found["grades"]:
                            print("El estudiante no tiene notas registradas")
                            continue
                        print(f"Calculando promedio de: {student_found["name"]}")
                        total_weight = 0
                        total_acumulate = 0
                        for n in student_found["grades"]:
                            percent =n["percentage"]
                            grade =n["note"]
                            total_weight += percent
                            total_acumulate += (grade * percent) / 100
                        if total_weight != 100:
                            print("Los porcentajes no suman 100%")
                            print(f"Suma actual: {total_weight}%")
                        print(f"Promedio: {round(total_acumulate, 2)}")
                    elif ask5 == 4:
                        if not list_students:
                            print("Estudiante no encontrado")

                        doc = int(input("Documento del estudiantes: "))
                        student1 = None
                        for st in list_students:
                            if st["document"] == doc:
                                student1 = st
                                break
                        if not student1:
                            print("Estudiante no encontrado")
                        if not student1["grades"]:
                            print("Estudiante no tiene notas registradas")
                            print("="*45)
                        for i,note in enumerate(student1["grades"], start=1):
                            print(f"{i}) {note["subject_code"]} {note["note"]} {note["percentage"]}%")
                        try:
                            index = int(input("Numero de la nota a borrar: "))
                            index -= 1 
                            if index <0 or index >= len(student1["grades"]):
                                print("Numero fuera de rango")
                                continue
                            remove = student1["grades"].pop(index)
                            print(f"Nota {remove["note"]} Eliminada correctamente")
                        except ValueError:
                            print("Opciones no validas")
                except ValueError:                    
                    print(close_numbers)
        elif ask ==5:
            while True:
                print("==== Menu de reportes y estadisticas ====")
                print("1. Promedios detallados por estudiante")
                print("2. Estudiante con mejor promedio")
                print("3. Porcentaje general del grupo")
                print("4. Promedio general del grupo")
                print("5. Ranking de estudiantes")
                print("6. Volver al menu principal")
                try:
                    ask6 = int(input("\n Seleccione la opcion: "))
                except ValueError:
                    print(close_numbers)
                    continue
                if ask6 <1 or ask6 > 6:
                    print(close_numbers)
                    continue
                elif ask6 == 6:
                    print(program_close)
                    break

                elif ask6 == 1:   # agregar  todos los estudiantes
                    if not list_students:
                        print("No hay estudiantes registrados")
                        continue

                    for st in list_students:
                        if not st["grades"]:
                            print(f"{st["name"]} No tienes notas registradas")
                            continue

                    total = 0
                    proms = 0

                    print(f"Estudiante {st["name"]}")
                    print("Notas: ")

                    for g in st["grades"]:
                        print(f" * {g["note"]} ({g["percentage"]}%)")
                        total += g["percentage"]
                        proms += (g["note"] * g["percentage"]) / 100

                    print(f"Promedio final: {round(proms, 2)}")

                elif ask6 == 2:
                    best_student = None
                    best_prom = -1

                    for st in list_students:
                        if not st["grades"]:
                            continue

                        total = 0
                        proms = 0
                        for g in st["grades"]:
                            total += g["percentage"]
                            proms += (g["note"] * g["percentage"]) / 100

                        if proms > best_prom:
                            best_prom = proms
                            best_student = st

                    if best_student:
                        print(f"El mejor estudiante {best_student['name']} con promedio {round(best_prom, 2)}")

                    else:
                        print("No hay notas registras")

                elif ask6 == 3:
                    total = 0
                    approve = 0
                    for st in list_students:
                        if not st["grades"]:
                            continue

                        total += 1
                        total_weight = 0
                        proms = 0
                        for g in st["grades"]:
                            total_weight +=g["percentage"]
                            proms += (g["note"] * g["percentage"]) / 100

                        if proms >=3.0:
                            approve += 1

                    if total ==0:
                        print("No hay notas para calcular porcentaje")
                    else:
                        percent = (approve/total)*100
                        print(f"Aprovacion del grupo {percent:.2f}%")

                elif ask6 == 4:
                    total_of_notes = []
                    for st in list_students:
                        if not st["grades"]:
                            continue

                        total_weight = 0
                        proms = 0

                        for g in st["grades"]:
                            total_weight +=g["percentage"]
                            proms += (g["note"] * g["percentage"]) / 100

                            total_of_notes.append(proms)

                        if not total_of_notes:
                            print("No hay promedios para calcular")
                        else:
                            proms = sum(total_of_notes) / len(total_of_notes)
                            print(f"Promedio general del grupo {proms:.2f}")

                elif ask6 == 5:
                    ranking = []
                    for st in list_students:
                        if not st["grades"]:
                            continue

                        total_weight = 0
                        proms = 0
                        for g in st["grades"]:
                            total_weight += g["percentage"]
                            proms += (g["note"] * g["percentage"]) / 100

                        ranking.append((st["name"], proms))

                    ranking.sort(key=lambda x: x[1], reverse=True)  # Ordena la lista de mayor a menor usando sort(). Sirve para ordenar la lista ranking de mayor a menor, usando como criterio el promedio de cada estudiante.
                        #  key define por qué se va a ordenar la lista. x es cada tupla de la lista x[1] significa "el segundo elemento de la tupla" ¿Cuál es ese segundo elemento? → el promedio “Ordena los estudiantes según su promedio”
                    for i,(name,prom) in enumerate(ranking, start=1):
                        print(f"{i}) Nombre: {name} promedio: {prom:.2f}")
    except ValueError:
        print(close_numbers)
