###	Opción B — Gestor de Tareas Express: Permite agregar tareas pendientes, 
### ver la lista numerada, marcar tareas como completadas y guardarlas en un archivo de texto (.txt).

def agregar_tarea(tareas):
                    tarea = input("Ingrese la tarea pendiente: ")
                    tareas.append(tarea)
                    print("Tarea agregada exitosamente.")
def ver_lista_tareas(tareas):
                    if not tareas:
                        print("No hay tareas pendientes.")
                    else:
                        print("\nLista de Tareas Pendientes:")
                        for i, tarea in enumerate(tareas, start=1):
                            print(f"{i}. {tarea}")

def marcar_tarea_como_completada(tareas):
                    if not tareas:
                        print("No hay tareas pendientes.")
                    else:
                        ver_lista_tareas(tareas)
                        try:
                            indice = int(input("Ingrese el número de la tarea a marcar como completada: ")) - 1
                            if 0 <= indice < len(tareas):
                                tareas.pop(indice)
                                print("Tarea marcada como completada.")
                            else:
                                print("Índice inválido.")
                        except ValueError:
                            print("Por favor, ingrese un número válido.")   
def guardar_tareas_en_archivo(tareas):
                    if not tareas:
                        print("No hay tareas pendientes para guardar.")
                    else:
                        with open("tareas.txt", "w") as archivo:
                            for tarea in tareas:
                                archivo.write(tarea + "\n")
                        print("Tareas guardadas en 'tareas.txt' exitosamente.")

def mostrar_menu(tareas):
    while True: 
        print("\n---Gestor de Tareas Express---")
        print("1. Agregar tarea pendiente")
        print("2. Ver lista de tareas")
        print("3. Marcar tarea como completada")
        print("4. Guardar tareas en archivo")
        print("5. Salir")
    
        opcion = input("Seleccione una opción (1-5): ")
    
        
        match opcion:
            
            case "1":agregar_tarea(tareas)
            case "2":ver_lista_tareas(tareas)
            case "3":   marcar_tarea_como_completada(tareas)        
            case "4":   guardar_tareas_en_archivo(tareas)  
            case "5":
                print("¡Hasta luego!")
                break # rompe el ciclo y el programa termina!!!! aqui va esto porque  en la opcion 5 no estaba funcionando bien la opcion de salir
            case _:
                print("Opción inválida, intente de nuevo.")

                
            
            
def main():
    tareas=[]
    mostrar_menu(tareas)
if __name__ == "__main__":
    main()
    
