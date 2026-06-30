import wx

class Creditos(wx.Dialog):
    def __init__(self, parent):
        # Agrandamos el diálogo a 500x450 para que el texto respire
        super().__init__(parent, title="Acerca de", size=(500, 450))
        self.SetBackgroundColour(wx.Colour(255, 255, 255))
        
        sizer = wx.BoxSizer(wx.VERTICAL)
        
        texto_completo = (
            "Gestión Académica Simplificada\n\n"
            "1.0\n\n"
            "Este sistema fue desarrollado por Adolfo Ramírez y Julio Cristaldo.\n\n"
            "Queda prohibida la reproducción, distribución o modificación total o parcial "
            "del software sin autorización de sus autores.\n\n"
            "©2026 Adolfo Ramírez y Julio Cristaldo. Todos los derechos reservados."
        )
        
        # Usamos un TextCtrl multilínea con scroll vertical automático
        # Esto es mucho más estable que un StaticText para textos largos
        txt_display = wx.TextCtrl(self, value=texto_completo, 
                                  style=wx.TE_MULTILINE | wx.TE_READONLY | wx.TE_CENTRE | wx.BORDER_NONE)
        txt_display.SetBackgroundColour(wx.Colour(255, 255, 255))
        
        # Botón Volver con estilo azul
        btn_volver = wx.Button(self, label="Volver", size=(100, 35))
        btn_volver.SetBackgroundColour(wx.Colour(13, 90, 173))
        btn_volver.SetForegroundColour(wx.Colour(255, 255, 255))
        btn_volver.Bind(wx.EVT_BUTTON, lambda e: self.EndModal(wx.ID_OK))
        
        sizer.Add(txt_display, 1, wx.ALL | wx.EXPAND, 20)
        sizer.Add(btn_volver, 0, wx.ALL | wx.ALIGN_CENTER, 10)
        
        self.SetSizer(sizer)
        self.CenterOnParent()

def mostrar_creditos(parent):
    dlg = Creditos(parent)
    dlg.ShowModal()
    dlg.Destroy()