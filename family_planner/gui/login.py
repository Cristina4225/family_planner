import wx
import data_manager
from .main_frame import MainFrame

class LoginFrame(wx.Frame):
    def __init__(self):
        super().__init__(None, title="Family Planer - Login", size=(350, 340), style=wx.DEFAULT_FRAME_STYLE & ~(wx.RESIZE_BORDER | wx.MAXIMIZE_BOX))

        panel = wx.Panel(self)
        panel.SetBackgroundColour(wx.Colour(240, 244, 248))
        
        v_sizer = wx.BoxSizer(wx.VERTICAL)
#Campo de texto

        lbl_user = wx.StaticText(panel, label="Usuario:")
        self.txt_user = wx.TextCtrl(panel)

        lbl_pass = wx.StaticText(panel, label="Clave:")
        self.txt_pass = wx.TextCtrl(panel, style=wx.TE_PASSWORD)

#Botones
        btn_ingresar = wx.Button(panel, label="INGRESAR")
        btn_registrar = wx.Button(panel, label="REGISTRAR NUEVO USUARIO")
#Eventos para que respondan al hacer clic
        btn_ingresar.Bind(wx.EVT_BUTTON, self.on_login)
        btn_registrar.Bind(wx.EVT_BUTTON, self.on_register)

#Diseño visual (Acomodamos los elementos en fila)

        v_sizer.Add(lbl_user, 0, wx.ALL | wx.EXPAND, 10)
        v_sizer.Add(self.txt_user, 0, wx.LEFT | wx.RIGHT | wx.EXPAND, 10)
        v_sizer.Add(lbl_pass, 0,wx.ALL | wx.EXPAND, 10)
        v_sizer.Add(self.txt_pass, 0, wx.LEFT | wx.RIGHT | wx.EXPAND, 10)
        
        v_sizer.AddSpacer(15)
        v_sizer.Add(btn_ingresar, 0, wx.ALIGN_CENTER | wx.ALL, 5)
        v_sizer.Add(btn_registrar, 0,wx.ALIGN_CENTER | wx.ALL, 5)

        panel.SetSizer(v_sizer)
        self.Show()

    def on_login(self, event):
        usuario = self.txt_user.GetValue().strip()
        clave = self.txt_pass.GetValue().strip()

        usuarios_registrados = data_manager.cargar_usuarios()

        if usuario in usuarios_registrados and usuarios_registrados[usuario] == clave:
           wx.MessageBox("¡Ingreso exitoso!", "Bienvenido", wx.OK | wx.ICON_INFORMATION)
           self.Close()
           main_frame = MainFrame()
           main_frame.Show()
        else:
              wx.MessageBox("Usuario o contraseña incorrectos.", "Error de Autenticación", wx.OK | wx.ICON_ERROR)

    def on_register(self, event):
          usuario = self.txt_user.GetValue().strip()
          clave = self.txt_pass.GetValue().strip()

          if not usuario or not clave:
                wx.MessageBox("Por favor, completta ambos campos para registrarte.", "Campos Vacíos", wx.OK | wx.ICON_WARNING)
                return
          
          usuarios_registrados = data_manager.cargar_usuarios()

          if usuario in usuarios_registrados:
                wx.MessageBox("Este nombre de usuario ya existe.", "Error", wx.OK | wx.ICON_WARNING)
          else:
                data_manager.guardar_usuario(usuario, clave)
                wx.MessageBox(f"¡Usuario '{usuario}' registrado con éxito!\nYa puedes iniciar sesión.", "Registro Completado", wx.OK | wx.ICON_INFORMATION)
                self.txt_user.SetValue("")
                self.txt_pass.SetValue("")
        



