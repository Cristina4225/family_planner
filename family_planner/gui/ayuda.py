import wx
def mostrar_acerca_de():
    info_texto = (
        "Proyecto: Family Planner (Agenda Familiar)\n"
        "Alumna: Cristina A.Ibarra - Comisión 4\n"
        "Carrera: Tecnicatura en Desarrollo de Software\n"
        "Universidad Nacional de Pilar\n\n"
        "Descripción:\n"
        "Family Planner es una aplicación pensada para ayudar a las familias a organizar"
        "los horarios escolares y actividades extracurriculares de sus hijos."

    )
    wx.MessageBox(info_texto, "Acerca de Family Planner", wx.OK | wx.ICON_INFORMATION)

    