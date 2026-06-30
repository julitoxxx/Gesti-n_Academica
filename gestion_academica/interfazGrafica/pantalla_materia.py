#importamos las bibliotecas necesarias
import wx
import wx.html #esta biblioteca es para poder imprimir la lista de alumnos en un formato HTML
from moldes.alumno import Alumno

class MateriaPanel(wx.Panel):
    def __init__(self, parent, materia, admin_bd, index_materia):
        super().__init__(parent)
        self.materia = materia
        self.admin_db = admin_bd
        self.index_materia = index_materia 
        
#Variables para saber si estamos editando o agregando
        self.alumno_en_edicion = None 
        
#Color de fondo blanco para el panel
        self.SetBackgroundColour(wx.Colour(255, 255, 255))
        self.main_sizer = wx.BoxSizer(wx.VERTICAL)
        
#Paleta de colores para los botones
        color_azul = wx.Colour(13, 90, 173)
        color_blanco = wx.Colour(255, 255, 255)
        
#Panel superior (Buscador, Editar Notas, Imprimir, Guardar)
        self.panel_normal = wx.Panel(self)
        self.panel_normal.SetBackgroundColour(wx.Colour(255, 255, 255))
        sizer_normal = wx.BoxSizer(wx.HORIZONTAL)
        
        self.btn_atras = wx.Button(self.panel_normal, label="Atrás")
        
        self.txt_buscador = wx.TextCtrl(self.panel_normal, value="")
        self.txt_buscador.SetHint("Buscar por DNI...")
        
        self.btn_modo_edicion = wx.Button(self.panel_normal, label="Modo edición")
        self.btn_editar_notas = wx.Button(self.panel_normal, label="Editar notas")
        self.btn_imprimir = wx.Button(self.panel_normal, label="Imprimir Lista")
        self.btn_guardar = wx.Button(self.panel_normal, label="Guardar")
        
#Aplicamos el estilo azul a los botones del panel normal
        for btn in (self.btn_atras, self.btn_modo_edicion, self.btn_editar_notas, self.btn_imprimir, self.btn_guardar):
            btn.SetBackgroundColour(color_azul)
            btn.SetForegroundColour(color_blanco)
        
        sizer_normal.Add(self.btn_atras, 0, wx.ALL|wx.CENTER, 5)
        sizer_normal.Add(self.txt_buscador, 1, wx.ALL|wx.CENTER, 5)
        sizer_normal.Add(self.btn_modo_edicion, 0, wx.ALL|wx.CENTER, 5)
        sizer_normal.Add(self.btn_editar_notas, 0, wx.ALL|wx.CENTER, 5)
        sizer_normal.Add(self.btn_imprimir, 0, wx.ALL|wx.CENTER, 5)
        sizer_normal.Add(self.btn_guardar, 0, wx.ALL|wx.CENTER, 5)
        self.panel_normal.SetSizer(sizer_normal)
        
#Panel de edición (botones de Agregar/Editar Alumno)
        self.panel_edicion = wx.Panel(self)
        self.panel_edicion.SetBackgroundColour(wx.Colour(255, 255, 255))
        sizer_edicion = wx.BoxSizer(wx.HORIZONTAL)
        
        self.btn_atras_ed = wx.Button(self.panel_edicion, label="Atrás")
        self.txt_nombre = wx.TextCtrl(self.panel_edicion, value="")
        self.txt_nombre.SetHint("Nombre")
        self.txt_apellido = wx.TextCtrl(self.panel_edicion, value="")
        self.txt_apellido.SetHint("Apellido")
        
        self.txt_dni = wx.TextCtrl(self.panel_edicion, value="")
        self.txt_dni.SetHint("DNI")
        self.txt_dni.SetMaxLength(8)
        
        self.btn_agregar = wx.Button(self.panel_edicion, label="+", size=(40, -1))
        self.btn_terminar = wx.Button(self.panel_edicion, label="Terminar")
        
#Aplicamos el estilo azul a los botones del panel de edición
        for btn in (self.btn_atras_ed, self.btn_agregar, self.btn_terminar):
            btn.SetBackgroundColour(color_azul)
            btn.SetForegroundColour(color_blanco)
        
        sizer_edicion.Add(self.btn_atras_ed, 0, wx.ALL|wx.CENTER, 5)
        sizer_edicion.Add(self.txt_nombre, 1, wx.ALL|wx.CENTER, 5)
        sizer_edicion.Add(self.txt_apellido, 1, wx.ALL|wx.CENTER, 5)
        sizer_edicion.Add(self.txt_dni, 1, wx.ALL|wx.CENTER, 5)
        sizer_edicion.Add(self.btn_agregar, 0, wx.ALL|wx.CENTER, 5)
        sizer_edicion.Add(self.btn_terminar, 0, wx.ALL|wx.CENTER, 5)
        self.panel_edicion.SetSizer(sizer_edicion)
        self.panel_edicion.Hide()
        
#lista de los alumnos en formato de tabla
        self.lista_alumnos = wx.ListCtrl(self, style=wx.LC_REPORT | wx.BORDER_SUNKEN)
        self.lista_alumnos.InsertColumn(0, "N°", width=50)
        self.lista_alumnos.InsertColumn(1, "Apellido", width=150)
        self.lista_alumnos.InsertColumn(2, "Nombre", width=150)
        self.lista_alumnos.InsertColumn(3, "DNI", width=100)
        self.lista_alumnos.InsertColumn(4, "Parcial 1", width=80)
        self.lista_alumnos.InsertColumn(5, "Parcial 2", width=80)
        self.lista_alumnos.InsertColumn(6, "Resultado", width=120)
        
#Título dinámico adaptado a la materia actual
        font_titulo = wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        mat_titulo = wx.StaticText(self, label=f"{materia.nombre} - Comisión {materia.comision}")
        mat_titulo.SetFont(font_titulo)

        # --- ENSAMBLAJE ---
        self.main_sizer.Add(self.panel_normal, 0, wx.EXPAND|wx.ALL, 5)
        self.main_sizer.Add(self.panel_edicion, 0, wx.EXPAND|wx.ALL, 5)
        self.main_sizer.Add(mat_titulo, 0, wx.ALIGN_CENTER|wx.ALL, 15)
        self.main_sizer.Add(self.lista_alumnos, 1, wx.EXPAND|wx.ALL, 10)
        
        self.SetSizer(self.main_sizer)
        
#Eventos de los botones y del buscador
        self.btn_modo_edicion.Bind(wx.EVT_BUTTON, self.activar_edicion)
        self.btn_terminar.Bind(wx.EVT_BUTTON, self.desactivar_edicion)
        self.btn_atras.Bind(wx.EVT_BUTTON, self.on_atras)
        self.btn_atras_ed.Bind(wx.EVT_BUTTON, self.on_atras)
        self.btn_agregar.Bind(wx.EVT_BUTTON, self.on_agregar)
        self.btn_editar_notas.Bind(wx.EVT_BUTTON, self.on_editar_notas)
        self.btn_imprimir.Bind(wx.EVT_BUTTON, self.on_imprimir)
        self.btn_guardar.Bind(wx.EVT_BUTTON, self.on_guardar) 
        self.txt_buscador.Bind(wx.EVT_TEXT, self.on_buscar)

        self.cargar_datos_lista()

#Logica de interfaz de eventos
    def activar_edicion(self, event):
        seleccion = self.lista_alumnos.GetFirstSelected()
        
        if seleccion != -1:
            #Si hay un alumno seleccionado y tocamos el boton de editar
            dni_seleccionado = self.lista_alumnos.GetItemText(seleccion, 3)
            for alumno in self.materia.alumnos:
                if alumno.dni == dni_seleccionado:
                    self.alumno_en_edicion = alumno
                    
                    # Cargamos sus datos en los recuadros
                    self.txt_nombre.SetValue(alumno.nombre)
                    self.txt_apellido.SetValue(alumno.apellido)
                    self.txt_dni.SetValue(alumno.dni)
                    
                    #Cambiamos el "+" por un tilde
                    self.btn_agregar.SetLabel("✓")
                    break
        else:
            #si tocamos en boton de editar sin tener seleccionado a nadie, nos ponemos en modo agregar
            self.alumno_en_edicion = None
            self.txt_nombre.SetValue("")
            self.txt_apellido.SetValue("")
            self.txt_dni.SetValue("")
            self.btn_agregar.SetLabel("+")
            
        self.panel_normal.Hide()
        self.panel_edicion.Show()
        self.Layout()

    def desactivar_edicion(self, event):
#Limpiamos todo por seguridad al salir
        self.alumno_en_edicion = None
        self.txt_nombre.SetValue("")
        self.txt_apellido.SetValue("")
        self.txt_dni.SetValue("")
        self.btn_agregar.SetLabel("+")
        
        self.panel_edicion.Hide()
        self.panel_normal.Show()
        self.Layout()

#Boton para volver a la pantalla de aulas
    def on_atras(self, event):
        from interfazGrafica.pantalla_aulas import AulasPanel
        self.GetParent().cambiar_panel(AulasPanel(self.GetParent()))

#Boton de guardar los cambios en la base de datos    
    def on_guardar(self, event):
        self.guardar_cambios()
        wx.MessageBox("Los datos y las notas de los alumnos han sido guardados correctamente en la base de datos.", "Guardado Exitoso", wx.ICON_INFORMATION)

#
    def cargar_datos_lista(self, filtro_dni=""):
        self.lista_alumnos.DeleteAllItems()
        for i, alumno in enumerate(self.materia.alumnos):
            if filtro_dni in alumno.dni or filtro_dni == "":
                index = self.lista_alumnos.InsertItem(self.lista_alumnos.GetItemCount(), str(i + 1))
                self.lista_alumnos.SetItem(index, 1, alumno.apellido)
                self.lista_alumnos.SetItem(index, 2, alumno.nombre)
                self.lista_alumnos.SetItem(index, 3, alumno.dni)
                self.lista_alumnos.SetItem(index, 4, str(alumno.parcial1))
                self.lista_alumnos.SetItem(index, 5, str(alumno.parcial2))
                self.lista_alumnos.SetItem(index, 6, alumno.calcular_resultado())

#Boton para agragar al alumno a la lista, o editarlo si ya estaba agregado
    def on_agregar(self, event):
        nombre = self.txt_nombre.GetValue().strip()
        apellido = self.txt_apellido.GetValue().strip()
        dni = self.txt_dni.GetValue().strip()
        
        #coondiciones para validar los datos ingresados
        if nombre and apellido and dni:
            if not all(c.isalpha() or c.isspace() for c in nombre):
                wx.MessageBox("El nombre no puede contener números ni símbolos.", "Error", wx.ICON_ERROR)
                return
            if not all(c.isalpha() or c.isspace() for c in apellido):
                wx.MessageBox("El apellido no puede contener números ni símbolos.", "Error", wx.ICON_ERROR)
                return
            
            nombre = nombre.title()
            apellido = apellido.title()

            if not dni.isdigit():
                wx.MessageBox("El DNI solo debe contener números.", "Error", wx.ICON_ERROR)
                return
                
            if len(dni) > 8:
                wx.MessageBox("El DNI no puede tener más de 8 cifras.", "Error", wx.ICON_ERROR)
                return

            if self.alumno_en_edicion:
                # Evita que le pongamos un DNI que ya tiene otro compañero
                if dni != self.alumno_en_edicion.dni:
                    if any(al.dni == dni for al in self.materia.alumnos):
                        wx.MessageBox("Ya existe otro alumno con ese DNI.", "Error", wx.ICON_ERROR)
                        return
                
                #Actualiza los datos del objeto en memoria
                self.alumno_en_edicion.nombre = nombre
                self.alumno_en_edicion.apellido = apellido
                self.alumno_en_edicion.dni = dni
                
                wx.MessageBox("Datos del alumno actualizados correctamente.", "Éxito", wx.ICON_INFORMATION)
                
                #Limpiamos los campos y volvemos al modo normal
                self.alumno_en_edicion = None
                self.txt_nombre.SetValue("")
                self.txt_apellido.SetValue("")
                self.txt_dni.SetValue("")
                self.btn_agregar.SetLabel("+")
                
                self.panel_edicion.Hide()
                self.panel_normal.Show()
                self.Layout()
                
            else:
                # Evita que agreguemos a alguien que ya existe
                if any(al.dni == dni for al in self.materia.alumnos):
                    wx.MessageBox("Ya existe un alumno con ese DNI en esta materia.", "Error", wx.ICON_ERROR)
                    return
                    
                nuevo_alumno = Alumno(nombre, apellido, dni)
                self.materia.agregar_alumno(nuevo_alumno)
                
                #Solo limpiamos los campos (para permitir seguir agregando en cadena)
                self.txt_nombre.SetValue("")
                self.txt_apellido.SetValue("")
                self.txt_dni.SetValue("")

            # Guarda en el JSON y recarga la lista para reflejar los cambios
            self.guardar_cambios()
            self.cargar_datos_lista()
            
        else:
            wx.MessageBox("Completá todos los datos para continuar.", "Error", wx.ICON_WARNING)

#agregar o modificar las notas de los alumnos
    def on_editar_notas(self, event):
        seleccion = self.lista_alumnos.GetFirstSelected()
        if seleccion != -1:
            dni_seleccionado = self.lista_alumnos.GetItemText(seleccion, 3)
            for alumno in self.materia.alumnos:
                if alumno.dni == dni_seleccionado:
                    
                    #Función interna para pedir la nota y validarla
                    def pedir_nota(titulo, nota_actual):
                        while True:
                            dlg = wx.TextEntryDialog(self, titulo, "Editar Notas (Acepta decimales)", str(nota_actual))#mensaje para el usuario
                            if dlg.ShowModal() == wx.ID_OK:
                                valor = dlg.GetValue().strip().replace(',', '.')
                                #le dice al programam que la nota debe ser un número entre 0 y 10, y que puede tener decimales
                                #en caso de que el usuario ingrese un valor inválido, se le mostrará un mensaje de error
                                try:
                                    nota_float = float(valor)
                                    if 0 <= nota_float <= 10:
                                        nota_redondeada = int(nota_float + 0.5)
                                        dlg.Destroy()
                                        return nota_redondeada
                                    else:
                                        wx.MessageBox("La nota debe estar entre el 0 y el 10.", "Error", wx.ICON_ERROR)
                                except ValueError:
                                    wx.MessageBox("Ingresá un número válido (ejemplo: 7.5 o 7,5).", "Error", wx.ICON_ERROR)
                            else:
                                dlg.Destroy() #Cierra el diálogo si el usuario cancela la operación
                                return None

                   #Anota, guarda y carga en la lista de alumnos la nota de los parciales
                    nueva_p1 = pedir_nota("Nota Parcial 1:", alumno.parcial1)
                    if nueva_p1 is not None:
                        alumno.parcial1 = nueva_p1
                        
                        nueva_p2 = pedir_nota("Nota Parcial 2:", alumno.parcial2)
                        if nueva_p2 is not None:
                            alumno.parcial2 = nueva_p2
                            
                        self.guardar_cambios()
                        self.cargar_datos_lista()
                    break
        else:
            #Mensaje de aviso si el usuario intenta editar notas sin seleccionar un alumno
            wx.MessageBox("Seleccioná un alumno de la lista primero.", "Aviso", wx.ICON_INFORMATION) 

#funcion que busca a un alumno de la lista por DNI
    def on_buscar(self, event):
        texto = self.txt_buscador.GetValue()
        self.cargar_datos_lista(filtro_dni=texto)

#Boton para guardar los cambios en la base de datos
    def guardar_cambios(self):
        materias_existentes = self.admin_db.leer_datos()
        materias_existentes[self.index_materia] = self.materia
        self.admin_db.guardar_datos(materias_existentes)

#Funcion para imprimir la lista de alumnos en un documento tipo PDF
    def on_imprimir(self, event):
        #instrucciones para el usuario sobre cómo imprimir la lista de alumnos en un formato de impresión
        mensaje = (
            "Seguí los siguientes pasos para exportar la lista a un formato de impresión:\n\n"
            "1. Selecciona \"Print to File\"\n"
            "2. Se habilitará una opción llamada file en la parte inferior, a su derecha la ruta de la ubicación, clickear la ruta para elegir donde guardarlo, con su configuración previa (recomendamos dejarlo por defecto).\n"
            "3. Presiona \"Print\" para guardar el archivo en el formato y ubicación elegidos."
        )
        
        wx.MessageBox(mensaje, "Instrucciones de impresión", wx.OK | wx.ICON_INFORMATION)
        
        #importamos la clase html.HtmlEasyPrinting para poder imprimir la lista de alumnos en un formato
        impresora = wx.html.HtmlEasyPrinting("Imprimir")
        
        html = "<html><body>"
        html = html + "<h1>Universidad:" + str(self.materia.institucion) + "</h1>"
        html = html + "<h2>Lista de: " + str(self.materia.nombre) + "</h2>"
        html = html + "<h3>Comision: " + str(self.materia.comision) + "</h3>"
        html = html + "<h3>Año: " + str(self.materia.anio) + "</h3>"
        html = html + "<hr>"
        
        html = html + "<table border='1'>"
        html = html + "<tr>"
        html = html + "<th>Numero</th>"
        html = html + "<th>Apellido</th>"
        html = html + "<th>Nombre</th>"
        html = html + "<th>DNI</th>"
        html = html + "<th>Nota 1</th>"
        html = html + "<th>Nota 2</th>"
        html = html + "<th>Resultado final</th>"
        html = html + "</tr>"
        
        contador = 1
        for alumno in self.materia.alumnos:
            html = html + "<tr>"
            html = html + "<td>" + str(contador) + "</td>"
            html = html + "<td>" + str(alumno.apellido) + "</td>"
            html = html + "<td>" + str(alumno.nombre) + "</td>"
            html = html + "<td>" + str(alumno.dni) + "</td>"
            html = html + "<td>" + str(alumno.parcial1) + "</td>"
            html = html + "<td>" + str(alumno.parcial2) + "</td>"
            html = html + "<td>" + str(alumno.calcular_resultado()) + "</td>"
            html = html + "</tr>"
            
            contador = contador + 1
            
        html = html + "</table>"
        html = html + "</body></html>"
        
        impresora.PrintText(html)