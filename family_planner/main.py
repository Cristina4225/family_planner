import wx
from splash import SplashScreen

if __name__ == "__main__":
    app = wx.App()
    SplashScreen() #Llama al Splash Screen modularizado
    app.MainLoop()