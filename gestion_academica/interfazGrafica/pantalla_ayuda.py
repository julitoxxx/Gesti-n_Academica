import wx

class Dialogo_Ayuda(wx.Dialog):
    def __init__(self, parent):
        # Agrandamos la ventana para que entre bien todo el texto
        super().__init__(parent, title="Guía del programa", size=(650, 500))
        
        panel = wx.Panel(self)
        panel.SetBackgroundColour(wx.Colour(255, 255, 255))
        sizer = wx.BoxSizer(wx.VERTICAL)
        
        # --- TEXTO DEL MANUAL ---
        texto_ayuda = (
            "GUÍA DEL PROGRAMA\n"
            "----------------------------------------------------------------------\n"
            "PANTALLA DE INICIO (Menú Principal)\n"
            "• Aulas: Abre la sección donde están guardadas todas tus materias.\n"
            "• Ayuda: Abre esta ventana emergente con el manual del sistema.\n"
            "• Créditos: Muestra la información de derechos de autor y desarrolladores.\n\n"
            
            "PANTALLA DE AULAS (Lista de Materias)\n"
            "• Volver: Te regresa a la pantalla de Inicio.\n"
            "• Crear una materia: Abre el formulario para registrar una nueva cursada.\n"
            "• Borrar materia: Activa el 'Modo Borrar'. Si tocás este botón, la próxima materia a la que le hagas clic será eliminada.\n"
            "• Cancelar borrado: Aparece solo si activaste el borrado. Desactiva el modo borrar.\n"
            "• (Clic en una materia): Si el modo borrar está apagado, abre el aula de esa materia para ver a los alumnos.\n\n"
            
            "PANTALLA DE CREAR NUEVA MATERIA (Formulario)\n"
            "• Atrás: Cancela la creación y te devuelve a la lista de aulas.\n"
            "• Siguiente: Valida los datos, crea la materia y te mete directamente a esa nueva aula.\n\n"
            
            "PANTALLA DEL AULA (Lista de Alumnos y Notas)\n"
            "• Atrás: Sale del aula y te devuelve a la lista de materias.\n"
            "• Barra 'Buscar por DNI...': Escribís ahí y filtra la lista mostrando solo al alumno que coincida.\n"
            "• Modo edición: Abre la barra superior para ingresar datos.\n"
            "    - Si no tocaste a ningún alumno: Se abre en modo 'Agregar nuevo'.\n"
            "    - Si hiciste clic en un alumno de la lista: Se abre en modo 'Editar', cargando sus datos automáticamente.\n"
            "        --- Sub-Panel de Edición (Cuando tocás 'Modo edición') ---\n"
            "        * Atrás: Oculta este panel y vuelve a mostrarte los botones normales del aula.\n"
            "        * Botón '+': Valida los datos ingresados y suma el nuevo alumno a la lista.\n"
            "        * Botón '✓': Guarda las correcciones hechas al Nombre, Apellido o DNI de un alumno existente.\n"
            "        * Terminar: Cierra el panel de edición, limpia los recuadros y devuelve a los botones principales.\n"
            "• Editar notas: Abre ventanas seguidas para poner la nota del Parcial 1 y Parcial 2 del alumno seleccionado.\n"
            "• Imprimir Lista: Abre la ventana de tu computadora para que guardes la tabla en formato PDF.\n"
            "• Guardar: Fuerza un guardado manual de toda la materia en la base de datos por seguridad."
        )
        
        # El TextCtrl ahora tiene un poco más de margen y otra fuente para ser más legible
        txt_ctrl = wx.TextCtrl(panel, value=texto_ayuda, style=wx.TE_MULTILINE | wx.TE_READONLY)
        font = wx.Font(10, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL)
        txt_ctrl.SetFont(font)
        
        self.btn_volver = wx.Button(panel, label="Volver", size=(120, 35))
        
        # --- ESTILO AZUL PARA EL BOTÓN ---
        color_azul = wx.Colour(13, 90, 173) 
        color_blanco = wx.Colour(255, 255, 255)
        
        self.btn_volver.SetBackgroundColour(color_azul)
        self.btn_volver.SetForegroundColour(color_blanco)
        
        # En Linux/Windows a veces es necesario borrar estilos nativos para que tome el color
        self.btn_volver.SetWindowStyleFlag(wx.NO_BORDER) 
        # ---------------------------------
        
        self.btn_volver.Bind(wx.EVT_BUTTON, self.on_volver)
        
        sizer.Add(txt_ctrl, 1, wx.ALL | wx.EXPAND, 15)
        sizer.Add(self.btn_volver, 0, wx.ALL | wx.CENTER, 10)
        
        panel.SetSizer(sizer)
        self.CenterOnParent()

    def on_volver(self, event):
        self.EndModal(wx.ID_OK)