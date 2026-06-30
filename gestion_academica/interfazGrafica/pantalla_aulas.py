#Importamos las bibliotecas necesarias
import wx
import wx.lib.scrolledpanel as scrolled
from database.manejador_BaseDatos import Manejador_base_datos
from interfazGrafica.pantalla_alertas import CrearMateriaPanel

#Esta clase es la pantalla donde vemos todas las materias guardadas como si fueran carpetas
class AulasPanel(wx.Panel):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

#pintamos el fondo de blanco
        self.SetBackgroundColour(wx.Colour(255, 255, 255))
        
#Esta seria para la funcion de borrar
        self.modo_borrar = False 
        
#Leemos el archivo JSON para saber si hay materias guardaas
        self.db_manager = Manejador_base_datos()
        self.materias = self.db_manager.leer_datos()

#creamos como una caja para indicar que debe apilar de arriba hacia abajo (vertical)   
        organizador_principal = wx.BoxSizer(wx.VERTICAL)
        
#Parte Superior (Botón Volver y Título)
        parte_superior = wx.BoxSizer(wx.VERTICAL)
        
        self.btn_volver = wx.Button(self, label="Volver")
        self.btn_volver.SetBackgroundColour(wx.Colour(13, 90, 173))
        self.btn_volver.SetForegroundColour(wx.Colour(255, 255, 255))
        self.btn_volver.Bind(wx.EVT_BUTTON, self.on_volver)
        
        lbl_titulo = wx.StaticText(self, label="Aulas")
        font_titulo = wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        lbl_titulo.SetFont(font_titulo)

# Metemos el botón y el título en la parte superior 
        parte_superior.Add(self.btn_volver, 0, wx.ALL, 10)
        parte_superior.Add(lbl_titulo, 0, wx.LEFT | wx.BOTTOM, 10)
        organizador_principal.Add(parte_superior, 0, wx.EXPAND)
        
#Esto seria la parte central (mensaje vacío o lista scrolleable)
        if not self.materias:

#Pantalla vacía (No hay materias), se muestra un mensaje en pantalla
            medio_sizer = wx.BoxSizer(wx.VERTICAL)
            lbl_vacio = wx.StaticText(self, label="No hay materias creadas. Presiona el botón de abajo para comenzar.")
            medio_sizer.AddStretchSpacer(1)
            medio_sizer.Add(lbl_vacio, 0, wx.ALIGN_CENTER)
            medio_sizer.AddStretchSpacer(1)
            organizador_principal.Add(medio_sizer, 1, wx.EXPAND)
        else:
 #Si hay materias, creamos un panel especial que permite hacer scroll hacia abajo
            self.scroll_panel = scrolled.ScrolledPanel(self, -1)
            self.scroll_panel.SetupScrolling(scroll_x=False, scroll_y=True)
            self.scroll_panel.SetBackgroundColour(wx.Colour(255, 255, 255))
            
            scroll_sizer = wx.BoxSizer(wx.VERTICAL)
            
            for i, materia in enumerate(self.materias):
#Damos una vueltaa por cada materia guardada y le armamos su "tarjetita" visual
                card_panel = wx.Panel(self.scroll_panel)
                card_panel.SetBackgroundColour(wx.Colour(240, 248, 255)) # Azul muy claro
                card_sizer = wx.BoxSizer(wx.VERTICAL)
                
 #Aca es donde armamos el cuadradito de la materia con un color celeste claro, el emoji y demas
                lbl_inst = wx.StaticText(card_panel, label=f"📁 {materia.institucion}")
                lbl_inst.SetFont(wx.Font(12, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
                
                detalles = f"{materia.nombre} | Comisión: {materia.comision} | Año: {materia.anio} | Localidad: {materia.localidad}"
                lbl_detalles = wx.StaticText(card_panel, label=detalles)
                
                card_sizer.Add(lbl_inst, 0, wx.ALL | wx.ALIGN_CENTER_HORIZONTAL, 10)
                card_sizer.Add(lbl_detalles, 0, wx.BOTTOM | wx.ALIGN_CENTER_HORIZONTAL, 10)
                card_panel.SetSizer(card_sizer)
                
#Cierre de función para guardar el índice de la materia al hacer clic
                def make_on_click(index):
                    def on_click(event):
                        self.abrir_o_borrar_materia(index)
                    return on_click
                
                click_handler = make_on_click(i)
#Vinculamos el clic en la tarjeta y en los textos
                card_panel.Bind(wx.EVT_LEFT_DOWN, click_handler)
                lbl_inst.Bind(wx.EVT_LEFT_DOWN, click_handler)
                lbl_detalles.Bind(wx.EVT_LEFT_DOWN, click_handler)
                
#Contenedor para simular el margen inferior entre carpetas
                card_border = wx.BoxSizer(wx.VERTICAL)
                card_border.Add(card_panel, 0, wx.EXPAND | wx.ALL, 2)
                
                scroll_sizer.Add(card_border, 0, wx.EXPAND | wx.LEFT | wx.RIGHT | wx.BOTTOM, 15)
                
            self.scroll_panel.SetSizer(scroll_sizer)
            organizador_principal.Add(self.scroll_panel, 1, wx.EXPAND | wx.ALL, 5)
            
#Parte Inferior (Botones Crear y Borrar)
        bottom_sizer = wx.BoxSizer(wx.HORIZONTAL)
        self.btn_crear = wx.Button(self, label="Crear una materia")
        self.btn_crear.SetBackgroundColour(wx.Colour(13, 90, 173))
        self.btn_crear.SetForegroundColour(wx.Colour(255, 255, 255))
        self.btn_crear.Bind(wx.EVT_BUTTON, self.on_crear)
        
        bottom_sizer.Add(self.btn_crear, 0, wx.ALL, 10)

#Solo mostramos el botón borrar si realmente hay materias creadas
        if self.materias:
            self.btn_borrar = wx.Button(self, label="Borrar materia")
            self.btn_borrar.SetBackgroundColour(wx.Colour(13, 90, 173))
            self.btn_borrar.SetForegroundColour(wx.Colour(255, 255, 255))
            self.btn_borrar.Bind(wx.EVT_BUTTON, self.toggle_modo_borrar)
            bottom_sizer.Add(self.btn_borrar, 0, wx.ALL, 10)
        
        organizador_principal.Add(bottom_sizer, 0, wx.ALIGN_LEFT)
        
        self.SetSizer(organizador_principal)
        
    def on_volver(self, event):
#Regresa al menú principal
        from interfazGrafica.pantalla_menu import HomePanel
        pantalla_home = HomePanel(self.parent)
        self.parent.cambiar_panel(pantalla_home)
        
    def on_crear(self, event):
#Va al formulario de creación
        pantalla_crear = CrearMateriaPanel(self.parent)
        self.parent.cambiar_panel(pantalla_crear)

    def toggle_modo_borrar(self, event):
#activamos o desactiva el estado de borrado de materias
        self.modo_borrar = not self.modo_borrar
        if self.modo_borrar:
            self.btn_borrar.SetLabel("Cancelar borrado")
            wx.MessageBox("Modo borrado activado.\nHacé clic en la materia que querés eliminar.", "Atención", wx.ICON_INFORMATION)
        else:
            self.btn_borrar.SetLabel("Borrar materia")
        self.Layout()
        
    def abrir_o_borrar_materia(self, index):
#Determina si la tarjeta clickeada debe abrirse o borrarse según el modo actual
        materia_seleccionada = self.materias[index]
        
        if self.modo_borrar:
#Preguntamos por las dudas antes de eliminar la materia (advertimos antes de ejecutar)
            dlg = wx.MessageDialog(self, f"¿Estás seguro que deseás borrar la materia '{materia_seleccionada.nombre}'?\n\nEsta acción no se puede deshacer.", 
                                   "Confirmar borrado", wx.YES_NO | wx.NO_DEFAULT | wx.ICON_WARNING)
            
#Forzamos a que los botones digan Sí y No en español (las opciones)
            dlg.SetYesNoLabels("Sí", "No")
            
            if dlg.ShowModal() == wx.ID_YES:
# La borramos de nuestra lista en la memoria RAM y después sobrescribimos el archivo JSON
                del self.materias[index]
                self.db_manager.guardar_datos(self.materias)
                
#Recargamos la interfaz para que desaparezca la carpeta
                from interfazGrafica.pantalla_aulas import AulasPanel
                self.parent.cambiar_panel(AulasPanel(self.parent))
            dlg.Destroy()
        else:
#Si no estaba borrando, simplemente le abrimos el aula para que vea a los alumnos que quiere
            from interfazGrafica.pantalla_materia import MateriaPanel
            pantalla_aula = MateriaPanel(self.parent, materia_seleccionada, self.db_manager, index)
            self.parent.cambiar_panel(pantalla_aula)