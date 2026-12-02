from rag.SinRag import SinRag
from rag.embeddings import ComparadorEmbeddings
from rag.CargarDocumento import CargarDocumento
from rag.dividir_chunks import DividirChunks
from rag.ragcompleto import ModeloRAG
from rag.buscar import Buscar

class MenuRag(object):
    def __init__(self):
        self.rag = None  # Inicializa la variable rag como None
    #def __init__(self, rag):
        #self.rag = rag

    def mostrar_menu(self):
        print("\n--- Menú RAG ---")
        print("1.Modelo sin conocimiento de tus documentos")
        print("2.Cargar archivos")
        print("3.Dividir en fragmenos o chunks")
        print("4.Embendir convertir fragmentos a numeros")
        print("5.Buscar")
        print("6.Almacen vectorial y busqueda semantica")
        print("7.Rag completo recuperar + generar")
        print("0. Salir")


    def ejecutar_opcion(self):
        while True:
            self.mostrar_menu()
            opcion = input("Seleccione una opción: ")

            if opcion == "1":
                sin_rag = SinRag()
                respuesta = sin_rag.pregunta()
                print("Respuesta del modelo SIN RAG:", respuesta, "\n")

            elif opcion == "2":
                cargar_documento = CargarDocumento()
                cargar_documento.cargar() 

            elif opcion == "3":
                dividir_chunks = DividirChunks()
                dividir_chunks.dividir()

            elif opcion == "4":
                comparador = ComparadorEmbeddings()
                comparador.comparar()

            elif opcion == "5":
                buscar = Buscar()
                buscar.buscar()

            elif opcion == "7":
                modelo_rag = ModeloRAG()
                modelo_rag.generar_respuesta()

            elif opcion == "0":
                print("Saliendo del menú RAG.")
                break

            else:
                print("Opción no válida. Intente nuevamente.")