# Autor: Alejandro Agudelo Marentes
# Encuesta  10 estudiantes
import os

class Estudiante:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        self.respuestas = {}                       # {texto_pregunta: texto_respuesta}

class Encuesta:
    def __init__(self, preguntas):
        self.preguntas = preguntas      
        self.respuestas = []                 # lista de dicionarios el cual es uno por estudiante

    def agregar_respuesta(self, estudiante):
        paquete = {
            "nombre": estudiante.nombre,
            "edad": estudiante.edad,
            "respuestas": estudiante.respuestas
        }
        self.respuestas.append(paquete)

    def mostrar_resultados(self):
        print("\n              RESULTADOS \n")
        for i, est in enumerate(self.respuestas, start=1):
            print(f"Estudiante #{i}: {est['nombre']} (edad: {est['edad']})")
            for pregunta, respuesta in est["respuestas"].items():
                print(f"  - {pregunta}{respuesta}")
            print("-" * 40)
        print("Total de respuestas:", len(self.respuestas))

def main():
    preguntas = [
        "1. ¿Prefiere trabajar solo o en equipo?: ",
        "2. ¿Cual ha sido su peor experiencia trabajando en equipo?: ",
        "3. ¿Cual ha sido su mejor experiencia trabajando en equipo?: ",
        "4. ¿Porque está estudiando su carrera?: ",
        "5. ¿Cual es la idea de su proyecto?: "
    ]

    encuesta = Encuesta(preguntas)

                                                                  # 10 estudiantes
    for x in range(1, 11):
        print(f"\n--- Estudiante #{x} de 10 ---")
        nombre = input("Nombre: ").strip()
        if nombre == "":
            nombre = f"Estudiante{x}"


        while True:
            edades = input("Edad: ").strip()
            if edades.isdigit():
                edad = int(edades)
                break
            print("Escribe un número para la edad.")

        est = Estudiante(nombre, edad)

        for preg in preguntas:
            resp = input(preg).strip()
            if resp == "":
                resp = "(sin respuesta)"
            est.respuestas[preg] = resp

        encuesta.agregar_respuesta(est)

    os.system("cls")                                                   # Muestra los resultados y resumen
    encuesta.mostrar_resultados()
    #encuesta.resumen()

if __name__ == "__main__":
    main()