from src.modelos.modelo_google import ModeloGoogle
from src.modelos.modelo_groq import ModeloGroq
from src.modelos.modelo_local import ModeloLocal
from src.modelos.modelo_local2 import ModeloLocal2
from src.modelos.prompt01 import Prompt01
from src.modelos.prompt02 import Prompt02
from src.modelos.prompt03 import Prompt03
from src.modelos.modelo_conectar import PromptConexion
from src.modelos.modelo_sin_memoria import ModeloSinMemoria
from src.modelos.modelo_con_memoria import ModeloConMemoria
from src.modelos.modelo_persistencia import ModeloPersistencia
from src.modelos.modelo_persistencia_ajuste import ModeloPersistenciaAjuste


import os
from rich.console import Console
from rich.markdown import Markdown

class MenuPrincipal():
    def __init__(self):
        self.console = Console()
        self.opcion = ""

    @staticmethod
    def limpiar_pantalla():
        os.system('cls' if os.name == 'nt' else 'clear')

    @staticmethod
    def pausar():
        input("Presione Enter para continuar...")

    def mostrar_menu(self):
        print("=== Menú Principal ===")
        print("1. Modelo Google API KEY")
        print("2. Modelo Groq API KEY")
        print("3. Modelo Local")
        print("4. Modelo Local 2")
        print("5. Prompt basico")
        print("6. Prompt basico 02")
        print("7. Prompt basico 03")
        print("8. Prompt conexion")
        print("9. Modelo sin memoria")
        print("10. Modelo con memoria")
        print("11. Modelo con persistencia")
        print("12. Modelo con persistencia ajustada")
        print("0. Salir")

    def ejecutar_opcion(self):
        while True:
            self.limpiar_pantalla()
            self.mostrar_menu()
            self.opcion = input("Seleccione una opción: ")

            if self.opcion == "1":
                modelo_google = ModeloGoogle()
                prompt = input("Ingrese su prompt: ")
                respuesta = modelo_google.generar_respuesta(prompt)
                print("Respuesta del modelo Google:", respuesta, "\n")
                self.console.print(Markdown(respuesta))


            elif self.opcion == "2":
                modelo_groq = ModeloGroq()
                prompt = input("Ingrese su prompt: ")
                respuesta = modelo_groq.generar_respuesta(prompt)
                print("Respuesta del modelo Groq:", respuesta, "\n")
                self.console.print(Markdown(respuesta))

            elif self.opcion == "3":
                modelo_local = ModeloLocal()
                prompt = input("Ingrese su prompt: ")
                respuesta = modelo_local.generar_respuestas(prompt)
                print("Respuesta del modelo local:", respuesta, "\n")
                self.console.print(Markdown(respuesta))
            
            elif self.opcion == "4":
                modelo_local = ModeloLocal2()
                prompt = input("Ingrese su prompt: ")
                respuesta = modelo_local.generar_respuestas(prompt)
                print("Respuesta del modelo local:", respuesta, "\n")
                self.console.print(Markdown(respuesta))

            elif self.opcion == "5":
                prompt01 = Prompt01()
                respuesta = prompt01.generar_respuestas()
                print("Respuesta del modelo local:", respuesta, "\n")
                self.console.print(Markdown(respuesta))
            
            elif self.opcion == "6":
                prompt02 = Prompt02()
                respuesta = prompt02.generar_respuestas()
                print("Respuesta del modelo local:", respuesta, "\n")
                self.console.print(Markdown(respuesta))

            elif self.opcion == "7":
                prompt03 = Prompt03()
                respuesta = prompt03.generar_respuestas()
                print("Respuesta del modelo local:", respuesta, "\n")
                self.console.print(Markdown(respuesta))

            elif self.opcion == "9":
                prompt = ModeloSinMemoria()
                prompt.generar_respuestas()
            
            elif self.opcion == "10":
                prompt = ModeloConMemoria()
                prompt.generar_respuestas()

            elif self.opcion == "11":
                prompt = ModeloPersistencia()
                prompt.generar_respuestas()

            elif self.opcion == "12":
                prompt = ModeloPersistenciaAjuste()
                prompt.generar_respuesta()
                
            elif self.opcion == "8":
                prompt = PromptConexion()
                respuesta = prompt.generar_respuestas()
                print("Respuesta del modelo local:", respuesta, "\n")
                self.console.print(Markdown(respuesta))

            elif self.opcion == "0":
                print("Saliendo del programa...")
                break

            else:
                print("Opción inválida. Por favor, seleccione una opción válida.")
            self.pausar()