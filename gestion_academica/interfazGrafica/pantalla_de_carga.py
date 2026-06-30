import wx
import wx.adv
import os

class PantallaCarga(wx.adv.SplashScreen):
    def __init__(self, parent=None):
#Calcula la ruta absoluta exacta para que nunca se pierda
        carpeta_ui = os.path.dirname(os.path.abspath(__file__))
        ruta_logo = os.path.join(carpeta_ui, "..", "assets", "logo.png")
        
#Carga la imagen como wx.Image primero para poder escalarla
        img = wx.Image(ruta_logo, wx.BITMAP_TYPE_ANY)
        
#Si carga bien, la escalamos y la pasamos a Bitmap. Si falla, se crea un espacio de imaegen vacio.
        if img.IsOk():
    #Escalamos el tamaño de la imagen
            img = img.Scale(400, 400, wx.IMAGE_QUALITY_HIGH)
            bitmap = wx.Bitmap(img)
        else:
    #Respaldo vacío en caso de que la ruta o la imagen fallen
            img_vacia = wx.Image(400, 400)
            bitmap = wx.Bitmap(img_vacia)

    #Configura el splash screen
        splash_style = wx.adv.SPLASH_CENTRE_ON_SCREEN | wx.adv.SPLASH_TIMEOUT
        super(PantallaCarga, self).__init__(bitmap, splash_style, 3000, parent, -1)