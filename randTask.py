# Importaciones necesarias

from kivy.app import App

from kivy.uix.gridlayout import GridLayout

from kivy.uix.boxlayout import BoxLayout

from kivy.uix.button import Button

from kivy.uix.textinput import TextInput

from kivy.uix.label import Label

from kivy.uix.spinner import Spinner

from kivy.uix.togglebutton import ToggleButton

from kivy.graphics import Color, Rectangle, RoundedRectangle

from kivy.animation import Animation

from kivy.properties import ListProperty, BooleanProperty, ObjectProperty

from kivy.core.window import Window  # Para manejar la ventana de la aplicación

import random

import json

 

# Clase para manejar la lógica del administrador de tareas

class TaskManagerLogic:

    def __init__(self, filas, columnas):

        # Inicializa la matriz de tareas con celdas vacías

        self.filas = filas

        self.columnas = columnas

        self.tareas = [["" for _ in range(columnas)] for _ in range(filas)]

   

    def agregar_tarea(self, tarea, categoria, celdas):

        # Agrega una tarea a la primera celda vacía que encuentre

        if not tarea:

            return "Error: La tarea no puede estar vacía"

       

        for fila in celdas:

            for celda in fila:

                if not celda.text:

                    celda.text = tarea

                    celda.background_color = categoria

                    return "Tarea agregada"

        return "Error: No hay espacio disponible"

   

    def tarea_aleatoria(self, celdas):

        # Selecciona una tarea aleatoria de las celdas no vacías

        tareas_disponibles = [celda for fila in celdas for celda in fila if celda.text]

        if tareas_disponibles:

            return random.choice(tareas_disponibles)

        return None

   

    def eliminar_tarea(self, tarea, celdas):

        # Elimina una tarea específica de las celdas

        for fila in celdas:

            for celda in fila:

                if celda.text == tarea:

                    celda.text = ""

                    celda.background_color = [1, 1, 1, 1]

                    return "Tarea eliminada"

        return "Error: Tarea no encontrada"

   

    def reiniciar_tabla(self, celdas):

        # Reinicia todas las celdas, eliminando su contenido

        for fila in celdas:

            for celda in fila:

                celda.text = ""

                celda.background_color = [1, 1, 1, 1]

        return "Tabla reiniciada"

   

    def guardar_tareas(self, celdas):

        # Guarda las tareas en un archivo JSON

        tareas = [[{'texto': celda.text, 'color': celda.background_color} for celda in fila] for fila in celdas]

        try:

            with open("tareas.json", "w") as archivo:

                json.dump(tareas, archivo)

            return "Tareas guardadas"

        except Exception as e:

            return f"Error al guardar tareas: {e}"

   

    def cargar_tareas(self, celdas):

        # Carga las tareas desde un archivo JSON

        try:

            with open("tareas.json", "r") as archivo:

                tareas = json.load(archivo)

            for i, fila in enumerate(tareas):

                for j, tarea in enumerate(fila):

                    if isinstance(tarea, dict) and 'texto' in tarea and 'color' in tarea:

                        celdas[i][j].text = tarea['texto']

                        celdas[i][j].background_color = tarea['color']

            return "Tareas cargadas"

        except FileNotFoundError:

            return "No se encontró el archivo de tareas"

        except Exception as e:

            return f"Error al cargar tareas: {e}"

 

# Clase principal de la aplicación

class TaskManagerApp(App):

    tareas = ListProperty([])  # Lista de tareas

    celda_seleccionada = ObjectProperty(None)  # Celda seleccionada

    modo_oscuro = BooleanProperty(False)  # Propiedad para alternar entre modo claro y oscuro

 

    def build(self):

        # Inicializa la lógica del administrador de tareas

        self.logic = TaskManagerLogic(5, 5)

       

        # Define colores modernos para las categorías

        self.categoria_manager = {

            'Rojo': [0.9, 0.4, 0.4, 0.9],  # Rojo pastel

            'Azul': [0.4, 0.6, 0.9, 0.9],  # Azul pastel

            'Verde': [0.4, 0.8, 0.6, 0.9],  # Verde pastel

            'Amarillo': [1.0, 0.8, 0.4, 0.9]  # Amarillo pastel

        }

       

        # Configura el color de fondo de la ventana

        Window.clearcolor = (0.95, 0.95, 0.95, 1)  # Fondo claro por defecto

       

        # Layout principal (vertical)

        self.root_layout = BoxLayout(orientation='vertical', padding=10, spacing=10)

 

        # Botón para alternar entre modo claro y oscuro

        self.boton_modo = ToggleButton(text='Modo Oscuro', size_hint=(0.2, 0.1), pos_hint={'top': 1},

                                      background_normal='', background_color=[0.2, 0.2, 0.2, 0.8],

                                      color=[1, 1, 1, 1], font_size=14, bold=True)

        self.boton_modo.bind(state=self.cambiar_modo)  # Vincula el evento de cambio de estado

        self.root_layout.add_widget(self.boton_modo)

 

        # Botón para minimizar la ventana

        boton_minimizar = Button(text='Minimizar', size_hint=(0.2, 0.1), pos_hint={'top': 1},

                                background_normal='', background_color=[0.2, 0.2, 0.2, 0.8],

                                color=[1, 1, 1, 1], font_size=14, bold=True)

        boton_minimizar.bind(on_press=self.minimizar_ventana)  # Vincula el evento de clic

        self.root_layout.add_widget(boton_minimizar)

 

        # Grid para las tareas (5x5)

        self.grid = GridLayout(cols=self.logic.columnas, size_hint=(1, 0.6), spacing=5)

        self.celdas = []

        for i in range(self.logic.filas):

            fila = []

            for j in range(self.logic.columnas):

                # Crea una celda (TextInput) para cada tarea

                celda = TextInput(multiline=False, font_size=14, halign='center', padding_y=(10, 10),

                                  background_normal='', background_color=[1, 1, 1, 0.9],

                                  foreground_color=[0, 0, 0, 1])

                celda.bind(text=self.update_task)  # Vincula el evento de cambio de texto

                self.grid.add_widget(celda)

                fila.append(celda)

            self.celdas.append(fila)

       

        # Layout para los botones de acciones

        botones_layout = GridLayout(cols=3, size_hint=(1, 0.2), spacing=10)

        botones = [

            ("Introduce tarea", self.agregar_tarea),

            ("Tarea aleatoria", self.tarea_aleatoria),

            ("Eliminar tarea", self.eliminar_tarea),

            ("Guardar tareas", self.guardar_tareas),

            ("Cargar tareas", self.cargar_tareas),

            ("Reiniciar", self.reiniciar_tabla)

        ]

       

        # Crea y añade los botones al layout

        for text, action in botones:

            boton = Button(text=text, on_press=action, font_size=14, bold=True,

                           background_normal='', background_color=[0.2, 0.6, 1, 0.9],

                           color=[1, 1, 1, 1], size_hint_y=None, height=50)

            boton.border_radius = [25,]  # Bordes redondeados

            botones_layout.add_widget(boton)

       

        # Entrada de texto para nuevas tareas

        self.entrada_tarea = TextInput(hint_text="Escribe una tarea aquí", font_size=16, size_hint=(0.7, 0.1),

                                      background_normal='', background_color=[1, 1, 1, 0.9],

                                      foreground_color=[0, 0, 0, 1])

       

        # Spinner para seleccionar la categoría de la tarea

        self.spinner_categoria = Spinner(

            text='Seleccionar categoría',

            values=['Rojo', 'Azul', 'Verde', 'Amarillo'],

            size_hint=(0.3, 0.1)

        )

        # Configura propiedades del Spinner después de crearlo

        self.spinner_categoria.background_normal = ''

        self.spinner_categoria.background_color = [0, 0, 0, 0.9]

        self.spinner_categoria.foreground_color = [0, 0, 0, 1]

       

        # Etiqueta para mostrar la tarea seleccionada

        self.recuadro_muestra = Label(text="Tarea: ", font_size=18, bold=True, color=[0, 0, 0, 1], size_hint=(1, 0.1))

       

        # Layout para la entrada de texto y el Spinner

        entrada_layout = BoxLayout(orientation='horizontal')

        entrada_layout.add_widget(self.entrada_tarea)

        entrada_layout.add_widget(self.spinner_categoria)

       

        # Añade todos los widgets al layout principal

        self.root_layout.add_widget(self.grid)

        self.root_layout.add_widget(botones_layout)

        self.root_layout.add_widget(entrada_layout)

        self.root_layout.add_widget(self.recuadro_muestra)

       

        # Aplica el tema inicial (claro/oscuro)

        self.actualizar_tema()

       

        # Carga las tareas guardadas (si existen)

        self.cargar_tareas()

        return self.root_layout

   

    def actualizar_tema(self):

        # Cambia el tema entre claro y oscuro

        if self.modo_oscuro:

            Window.clearcolor = (0.1, 0.1, 0.1, 1)  # Fondo oscuro

            self.boton_modo.text = 'Modo Claro'

            self.boton_modo.background_color = [0.4, 0.4, 0.4, 0.9]

        else:

            Window.clearcolor = (0.95, 0.95, 0.95, 1)  # Fondo claro

            self.boton_modo.text = 'Modo Oscuro'

            self.boton_modo.background_color = [0.2, 0.2, 0.2, 0.8]

   

    def cambiar_modo(self, instance, state):

        # Cambia el modo claro/oscuro cuando se presiona el botón

        self.modo_oscuro = state == 'down'

        self.actualizar_tema()

   

    def minimizar_ventana(self, instance):

        # Minimiza la ventana de la aplicación

        Window.minimize()

   

    def update_task(self, instance, value):

        # Actualiza la matriz de tareas cuando se modifica una celda

        for i in range(self.logic.filas):

            for j in range(self.logic.columnas):

                if self.celdas[i][j] == instance:

                    self.logic.tareas[i][j] = value

   

    def agregar_tarea(self, instance):

        # Agrega una tarea a la tabla

        tarea = self.entrada_tarea.text.strip()

        categoria = self.spinner_categoria.text

        color_categoria = self.categoria_manager.get(categoria, [1, 1, 1, 0.9])

       

        resultado = self.logic.agregar_tarea(tarea, color_categoria, self.celdas)

        self.recuadro_muestra.text = resultado

        self.recuadro_muestra.color = [1, 0, 0, 1] if "Error" in resultado else [0, 0, 0, 1]

        self.entrada_tarea.text = ""

        self.spinner_categoria.text = 'Seleccionar categoría'

   

    def tarea_aleatoria(self, instance):

        # Selecciona y muestra una tarea aleatoria

        celda_seleccionada = self.logic.tarea_aleatoria(self.celdas)

        if celda_seleccionada:

            self.recuadro_muestra.text = f"Tarea: {celda_seleccionada.text}"

            self.recuadro_muestra.color = celda_seleccionada.background_color

            celda_seleccionada.text = ""

            celda_seleccionada.background_color = [1, 1, 1, 0.9]

        else:

            self.recuadro_muestra.text = "No hay tareas disponibles"

            self.recuadro_muestra.color = [1, 0, 0, 1]

   

    def eliminar_tarea(self, instance):

        # Elimina una tarea específica

        tarea_a_eliminar = self.entrada_tarea.text.strip()

        resultado = self.logic.eliminar_tarea(tarea_a_eliminar, self.celdas)

        self.recuadro_muestra.text = resultado

        self.recuadro_muestra.color = [1, 0, 0, 1] if "Error" in resultado else [0, 0, 0, 1]

   

    def reiniciar_tabla(self, instance):

        # Reinicia todas las celdas de la tabla

        resultado = self.logic.reiniciar_tabla(self.celdas)

        self.recuadro_muestra.text = resultado

        self.recuadro_muestra.color = [0, 0, 0, 1]

   

    def guardar_tareas(self, instance):

        # Guarda las tareas en un archivo JSON

        resultado = self.logic.guardar_tareas(self.celdas)

        self.recuadro_muestra.text = resultado

        self.recuadro_muestra.color = [1, 0, 0, 1] if "Error" in resultado else [0, 0, 0, 1]

   

    def cargar_tareas(self, instance=None):

        # Carga las tareas desde un archivo JSON

        resultado = self.logic.cargar_tareas(self.celdas)

        self.recuadro_muestra.text = resultado

        self.recuadro_muestra.color = [1, 0, 0, 1] if "Error" in resultado else [0, 0, 0, 1]

 

# Punto de entrada de la aplicación

if __name__ == "__main__":

    # Configura la ventana para iniciar en pantalla completa

    Window.fullscreen = 'auto'  # 'auto' para pantalla completa o True

    TaskManagerApp().run()

 