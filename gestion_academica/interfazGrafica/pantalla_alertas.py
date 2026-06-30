#importamos las bibliotecas para el correcto funcionamiento de la interfaz grafica
import wx
import wx.lib.scrolledpanel as scrolled
from moldes.materia import Materia
from database.manejador_BaseDatos import Manejador_base_datos
from interfazGrafica.pantalla_materia import MateriaPanel

# ahora heredamos de la clase ScrolledPanel para crear un panel con scroll
class CrearMateriaPanel(scrolled.ScrolledPanel): 
    def __init__(self, parent):
        super().__init__(parent)
        
        self.SetBackgroundColour(wx.Colour(255, 255, 255))
        vbox = wx.BoxSizer(wx.VERTICAL)
        
        lbl_titulo = wx.StaticText(self, label="Crear Nueva Materia")
        lbl_titulo.SetFont(wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        
#Datos de la institución (los campos a rellenar de la universida para su creación)
        box_inst = wx.StaticBox(self, label="Datos de la Institución")
        sizer_inst = wx.StaticBoxSizer(box_inst, wx.VERTICAL)
        
        self.txt_inst_nombre = wx.TextCtrl(self)
        self.txt_inst_sede = wx.TextCtrl(self)
        self.txt_inst_localidad = wx.TextCtrl(self)
        
        sizer_inst.Add(wx.StaticText(self, label="Nombre de la Institución:"), 0, wx.TOP|wx.LEFT, 5)
        sizer_inst.Add(self.txt_inst_nombre, 0, wx.EXPAND|wx.ALL, 5)
        
#Acá indicamos que es opcional , lo hacemos de manerta visual porque los demas campos son obligatorios
        sizer_inst.Add(wx.StaticText(self, label="Sede o Campus (Opcional):"), 0, wx.TOP|wx.LEFT, 5)
        sizer_inst.Add(self.txt_inst_sede, 0, wx.EXPAND|wx.ALL, 5)
        
        sizer_inst.Add(wx.StaticText(self, label="Localidad:"), 0, wx.TOP|wx.LEFT, 5)
        sizer_inst.Add(self.txt_inst_localidad, 0, wx.EXPAND|wx.ALL, 5)
        
#Ahora los datos de la materia (los campos a rellenar de la materia)
        box_mat = wx.StaticBox(self, label="Datos de la Materia")
        sizer_mat = wx.StaticBoxSizer(box_mat, wx.VERTICAL)
        
        self.txt_mat_nombre = wx.TextCtrl(self)
        self.txt_mat_comision = wx.TextCtrl(self)
        self.txt_mat_anio = wx.TextCtrl(self)
        self.txt_mat_turno = wx.TextCtrl(self)
        
        sizer_mat.Add(wx.StaticText(self, label="Nombre de la materia:"), 0, wx.TOP|wx.LEFT, 5)
        sizer_mat.Add(self.txt_mat_nombre, 0, wx.EXPAND|wx.ALL, 5)
        sizer_mat.Add(wx.StaticText(self, label="Comisión:"), 0, wx.TOP|wx.LEFT, 5)
        sizer_mat.Add(self.txt_mat_comision, 0, wx.EXPAND|wx.ALL, 5)
        sizer_mat.Add(wx.StaticText(self, label="Año:"), 0, wx.TOP|wx.LEFT, 5)
        sizer_mat.Add(self.txt_mat_anio, 0, wx.EXPAND|wx.ALL, 5)
        sizer_mat.Add(wx.StaticText(self, label="Turno:"), 0, wx.TOP|wx.LEFT, 5)
        sizer_mat.Add(self.txt_mat_turno, 0, wx.EXPAND|wx.ALL, 5)
        
#Botonews para navegar entre pantallas (atras, siguiente)
        btn_sizer = wx.BoxSizer(wx.HORIZONTAL)
        self.btn_atras = wx.Button(self, label="Atrás", size=(100, 35))
        self.btn_siguiente = wx.Button(self, label="Siguiente", size=(100, 35))
        
        color_azul = wx.Colour(13, 90, 173) 
        color_blanco = wx.Colour(255, 255, 255)
        
        for btn in (self.btn_atras, self.btn_siguiente):
            btn.SetBackgroundColour(color_azul)
            btn.SetForegroundColour(color_blanco)

        self.btn_atras.Bind(wx.EVT_BUTTON, self.on_atras)
        self.btn_siguiente.Bind(wx.EVT_BUTTON, self.on_siguiente)
        
        btn_sizer.Add(self.btn_atras, 0, wx.ALL, 5)
        btn_sizer.Add(self.btn_siguiente, 0, wx.ALL, 5)
        
        vbox.Add(lbl_titulo, 0, wx.ALIGN_CENTER|wx.TOP|wx.BOTTOM, 15)
        vbox.Add(sizer_inst, 0, wx.EXPAND|wx.ALL, 10)
        vbox.Add(sizer_mat, 0, wx.EXPAND|wx.ALL, 10)
        vbox.Add(btn_sizer, 0, wx.ALIGN_RIGHT|wx.ALL, 10)
        
        h_sizer = wx.BoxSizer(wx.HORIZONTAL)
        h_sizer.AddStretchSpacer(1)
        h_sizer.Add(vbox, 2, wx.EXPAND | wx.ALL, 20)
        h_sizer.AddStretchSpacer(1)

        self.SetSizer(h_sizer)
        
#Acá indicamos que la pantalla tenga scroll vertical para poder ver todos los campos que son maás que la ventana
        self.SetupScrolling(scroll_x=False, scroll_y=True)

    def on_atras(self, event):
        from interfazGrafica.pantalla_aulas import AulasPanel
        self.GetParent().cambiar_panel(AulasPanel(self.GetParent()))

    def on_siguiente(self, event):
        # 1. Obtener valores limpiando espacios al inicio y final
        inst_nombre = self.txt_inst_nombre.GetValue().strip()
        inst_sede = self.txt_inst_sede.GetValue().strip()
        inst_localidad = self.txt_inst_localidad.GetValue().strip()
        mat_nombre = self.txt_mat_nombre.GetValue().strip()
        mat_comision = self.txt_mat_comision.GetValue().strip()
        mat_anio = self.txt_mat_anio.GetValue().strip()
        mat_turno = self.txt_mat_turno.GetValue().strip()

#Verificamos que no haya campos vacíos (excepto sede)
        campos_obligatorios = [inst_nombre, inst_localidad, mat_nombre, mat_comision, mat_anio, mat_turno]
        if not all(campos_obligatorios):
            wx.MessageBox("Debes completar todos los campos obligatorios (Sede es opcional).", "Error de validación", wx.ICON_WARNING)
            return

#Funciones auxiliares para verificar tipos (permitiendo espacios entre palabras)
        def es_solo_str(texto):
            return all(c.isalpha() or c.isspace() for c in texto)

        def es_str_int(texto):
            return all(c.isalnum() or c.isspace() for c in texto)

        def es_solo_int(texto):
            return texto.isdigit()

#Validar tipos de datos y acumular errores para luego mostrarlas juntos
        errores = []

        if not es_str_int(inst_nombre):
            errores.append("- Nombre Institución: Solo se permiten letras y números.")
        
        if inst_sede and not es_str_int(inst_sede):
            errores.append("- Sede/Campus: Solo se permiten letras y números.")
        
        if not es_solo_str(inst_localidad):
            errores.append("- Localidad: Solo se permiten letras.")
            
        if not es_solo_str(mat_nombre):
            errores.append("- Nombre de la Materia: Solo se permiten letras.")
            
        if not es_solo_int(mat_comision):
            errores.append("- Comisión: Solo se permiten números enteros.")
            
        if not es_solo_int(mat_anio):
            errores.append("- Año: Solo se permiten números enteros.")
            
        if not es_solo_str(mat_turno):
            errores.append("- Turno: Solo se permiten letras.")

#Acá mostramos todos los erroes juntos en un mensaje de alerta (ej, si el usuario ingresó letras en un campo que solo acepta números, etc)
        if errores:
            mensaje = "Por favor, corregí lo siguiente:\n\n" + "\n".join(errores)
            wx.MessageBox(mensaje, "Datos inválidos", wx.ICON_ERROR)
            return
            
#recien acá si todo esta bien, se guarda la materia
        nueva_materia = Materia(
            nombre=mat_nombre,
            comision=int(mat_comision),
            anio=int(mat_anio),
            turno=mat_turno,
            institucion=inst_nombre,
            sede=inst_sede,
            localidad=inst_localidad
        )
        
        bd = Manejador_base_datos()
        materias_existentes = bd.leer_datos()
        materias_existentes.append(nueva_materia)
        bd.guardar_datos(materias_existentes)
        wx.MessageBox(f"Materia '{nueva_materia.nombre}' creada con éxito.", "Éxito", wx.ICON_INFORMATION)
        
        indice_nueva_materia = len(materias_existentes) - 1
        panel_aula = MateriaPanel(self.GetParent(), nueva_materia, bd, indice_nueva_materia)
        self.GetParent().cambiar_panel(panel_aula)