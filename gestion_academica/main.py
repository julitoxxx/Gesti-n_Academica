#Importamos la librería wxPython para crear la interfaz gráfica
import wx
from interfazGrafica.pantalla_de_carga import PantallaCarga
from interfazGrafica.pantalla_menu import MainFrame

# Iniciamos la aplicación wxPython, mostrando primero la pantalla de carga (Splash Screen) y luego la ventana principal (MainFrame).
def main():
    app = wx.App(False)
    
#Muestra la pantalla de carga (Splash Screen)
    splash = PantallaCarga()
    splash.Show()

#Prepara la ventana principal
    frame = MainFrame()
    
#wx.CallLater permite que la ventana principal se muestre después de que el splash termine (3000 ms)
    wx.CallLater(3000, frame.Show)
    
#Inicia el bucle infinito que mantiene la ventana abierta, sin esto se cierra al toque
    app.MainLoop()

if __name__ == "__main__":
    main()