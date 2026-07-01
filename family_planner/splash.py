import wx
from gui.login import LoginFrame

class SplashScreen(wx.Frame):
    def __init__(self):
        super().__init__(None, title="Cargando...", size=(400, 250), style=wx.FRAME_SHAPED | wx.STAY_ON_TOP | wx.CENTER)
        panel = wx.Panel(self)
        panel.SetBackgroundColour(wx.Colour(45, 52, 71))

        sizer = wx.BoxSizer(wx.VERTICAL)
#Título Principal
        lbl_title = wx.StaticText(panel, label="FAMILY PLANNER", style=wx.ALIGN_CENTER)
        lbl_title.SetForegroundColour(wx.WHITE)
        lbl_title.SetFont(wx.Font(20, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))

#Subtítulo
        lbl_sub =wx.StaticText(panel, label="Organizador Familiar Escolar", style=wx.ALIGN_CENTER)
        lbl_sub.SetForegroundColour(wx.Colour(170, 170, 170))
        lbl_sub.SetFont(wx.Font(11, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL))


#Diseño y espaciado
        sizer.AddStretchSpacer()
        sizer.Add(lbl_title, 0, wx.ALIGN_CENTER | wx.ALL, 10)
        sizer.Add(lbl_sub, 0, wx.ALIGN_CENTER | wx.ALL, 5)
        sizer.AddStretchSpacer()
        panel.SetSizer(sizer)

#Temporizador
        self.timer = wx.Timer(self)
        self.Bind(wx.EVT_TIMER, self.on_timeout, self.timer)
        self.timer.Start(2500)
        self.Show()

    def on_timeout(self, event):
        self.timer.Stop()
        self.Close()
        login_frame = LoginFrame()
        login_frame.Show()
