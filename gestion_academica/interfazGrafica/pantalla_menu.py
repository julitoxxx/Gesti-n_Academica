import wx
import os
from interfazGrafica.pantalla_creditos import mostrar_creditos
from interfazGrafica.pantalla_ayuda import Dialogo_Ayuda

class MainFrame(wx.Frame):
    def __init__(self):
#Llama al constructor de la ventana base con título y tamaño inicial
        super().__init__(parent=None, title="Gestión Académica", size=(900, 750))
        self.Center() # Centra la ventana en la pantalla

#Sizer principal que se encargará de expandir el panel activo a pantalla completa
        self.sizer_principal = wx.BoxSizer(wx.VERTICAL)
        self.SetSizer(self.sizer_principal)
        
        # Inicializamos la aplicación mostrando la pantalla de inicio (HomePanel)
        self.panel_actual = HomePanel(self)
        self.sizer_principal.Add(self.panel_actual, 1, wx.EXPAND)
        self.Layout()

#Remplaza la ventana q teníamos por uno nuevo para que no se acumulen ventanas
    def cambiar_panel(self, nuevo_panel):
        self.sizer_principal.Detach(self.panel_actual)
        self.panel_actual.Destroy()
        
        self.panel_actual = nuevo_panel
        self.sizer_principal.Add(self.panel_actual, 1, wx.EXPAND)
        self.Layout()  # Fuerza a la interfaz a recalcular el espacio con los nuevos elementos


#Creamos la clase HomePanel que será la pantalla de inicio
class HomePanel(wx.Panel):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent  # Mantenemos la referencia al MainFrame contenedor
        
        self.SetBackgroundColour(wx.Colour(255, 255, 255)) # Fondo de color blanco

        main_sizer = wx.BoxSizer(wx.VERTICAL)

#Buscamos donde se encuentra el logo para mostrarlo en la pantalla de inicio
        carpeta_IG = os.path.dirname(os.path.abspath(__file__))
        ruta_logo = os.path.join(carpeta_IG, "..", "assets", "logo.png")
        
        img = wx.Image(ruta_logo, wx.BITMAP_TYPE_ANY)
        if img.IsOk():
            # Escalamos el logo para el menú (tamaño más pequeño que el splash)
            img = img.Scale(150, 150, wx.IMAGE_QUALITY_HIGH)
            bmp_logo = wx.Bitmap(img)
        else:
            img_vacia = wx.Image(150, 150)
            bmp_logo = wx.Bitmap(img_vacia)

        self.logo = wx.StaticBitmap(self, bitmap=bmp_logo)


#Textos de bienvenida
        menu_subtitulo = wx.StaticText(self, label="Gestión Académica Simplificada")
        menu_titulo = wx.StaticText(self, label="¡Bienvenido al sistema!")
        
        font_titulo = wx.Font(18, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        menu_titulo.SetFont(font_titulo)

#Botones del menú
        self.btn_aulas = wx.Button(self, label="Aulas", size=(200, 40))
        self.btn_ayuda = wx.Button(self, label="Ayuda", size=(200, 40))
        self.btn_creditos = wx.Button(self, label="Créditos", size=(200, 40))

#Estilo de los botones
        color_azul = wx.Colour(13, 90, 173)
        color_blanco = wx.Colour(255, 255, 255)
        
        for btn in (self.btn_aulas, self.btn_ayuda, self.btn_creditos):
            btn.SetBackgroundColour(color_azul)
            btn.SetForegroundColour(color_blanco)

#Eventos: conectamos los clics con sus funciones
        self.btn_aulas.Bind(wx.EVT_BUTTON, self.abrir_aulas)
        self.btn_ayuda.Bind(wx.EVT_BUTTON, self.abrir_ayuda)
        self.btn_creditos.Bind(wx.EVT_BUTTON, self.abrir_creditos)

#Agregamos los elementos al Sizer en orden
        main_sizer.AddStretchSpacer(1)
        main_sizer.Add(self.logo, 0, wx.ALL | wx.ALIGN_CENTER, 10) # Logo arriba de todo
        main_sizer.Add(menu_subtitulo, 0, wx.ALL | wx.ALIGN_CENTER, 5)
        main_sizer.Add(menu_titulo, 0, wx.ALL | wx.ALIGN_CENTER, 10)
        main_sizer.Add(wx.StaticLine(self, size=(300, -1)), 0, wx.ALL | wx.ALIGN_CENTER, 20)
        main_sizer.Add(self.btn_aulas, 0, wx.ALL | wx.ALIGN_CENTER, 5)
        main_sizer.Add(self.btn_ayuda, 0, wx.ALL | wx.ALIGN_CENTER, 5)
        main_sizer.Add(self.btn_creditos, 0, wx.ALL | wx.ALIGN_CENTER, 5)
        main_sizer.AddStretchSpacer(1)

        self.SetSizer(main_sizer)

#Funciones de navegación interconectadas
    
    def abrir_aulas(self, event):
#Cargamos el nuevo panel de la lista de materias y reemplazamos la pantalla
        from interfazGrafica.pantalla_aulas import AulasPanel
        pantalla_aulas = AulasPanel(self.parent)
        self.parent.cambiar_panel(pantalla_aulas)

    def abrir_ayuda(self, event):
        dialogo = Dialogo_Ayuda(self)
        dialogo.ShowModal()
        dialogo.Destroy()

    def abrir_creditos(self, event):
        mostrar_creditos(self)