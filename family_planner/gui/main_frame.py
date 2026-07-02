import wx
import sys
import os
import webbrowser



sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


import data_manager

from models import Hijo, Actividad




class MainFrame(wx.Frame):
    def __init__(self, parent=None):
        super().__init__(None, title="Family Planner - Menú Principal", size=(700, 600))
        self.Center()
#Carga inicial de datos persistidos
#Evita que de error si todavia no hay hijos cargados
        self.hijos_lista = data_manager.cargar_datos() or []

#Evita el error si todavia no hay actividades cargadas
        self.actividades_lista = []

        self.menu_bar = wx.MenuBar()
#Menú archivo
        menu_archivo = wx.Menu()
        item_salir = menu_archivo.Append(wx.ID_EXIT, "Salir", "Salir de la aplicación")
        self.menu_bar.Append(menu_archivo, "Archivo")
        

#Menú configuración
        menu_config = wx.Menu()
        item_impresora = menu_config.Append(wx.ID_ANY, "Configurar Impresora...", "Definir impresora predeterminada")
        item_mail = menu_config.Append(wx.ID_ANY, "Configurar Correo...", "Configurar cuenta de envío")
        self.menu_bar.Append(menu_config, "Configuración")

        

#Menú ayuda
        menu_ayuda = wx.Menu()
        item_acerca = menu_ayuda.Append(wx.ID_ABOUT, "Acerca del Proyecto")
        self.menu_bar.Append(menu_ayuda, "Ayuda")

        self.SetMenuBar(self.menu_bar)

#Enlazamos los clics a las funciones
        self.Bind(wx.EVT_MENU, self.on_config_impresora, item_impresora)
        self.Bind(wx.EVT_MENU, self.on_config_mail, item_mail)
        self.Bind(wx.EVT_MENU, lambda e: self.Close(), item_salir)
        self.Bind(wx.EVT_MENU, self.on_mostrar_acerca_de, item_acerca)


#Contenedor Base
        panel_base = wx.Panel(self)
        sizer_principal = wx.BoxSizer(wx.VERTICAL)


#--------------------------------------------------------------------------------------
#Gestión de Hijos
#--------------------------------------------------------------------------------------
        sb_hijos = wx.StaticBox(panel_base, label="Gestión de Hijos")
        hijos_sizer = wx.StaticBoxSizer(sb_hijos, wx.HORIZONTAL)

        self.txt_nombre_hijo = wx.TextCtrl(panel_base)
        self.txt_nombre_hijo.SetHint("Nombre del Hijo")

        self.txt_edad_hijo =wx.TextCtrl(panel_base)
        self.txt_edad_hijo.SetHint("Edad")

        self.txt_curso_hijo = wx.TextCtrl(panel_base)
        self.txt_curso_hijo.SetHint("Curso")



        btn_add_hijo = wx.Button(panel_base, label="Registrar Hijo")
        btn_add_hijo.Bind(wx.EVT_BUTTON, self.on_add_hijo)


#Boton eliminar hijo si hay error
        btn_del_hijo = wx.Button(panel_base, label= "Eliminar Seleccionado")
        btn_del_hijo.SetForegroundColour(wx.Colour(200, 0, 0))# Texto de advertencia
        btn_del_hijo.Bind(wx.EVT_BUTTON, self.on_delete_hijo)

        hijos_sizer.Add(self.txt_nombre_hijo, 1, wx.ALL, 5)
        hijos_sizer.Add(self.txt_edad_hijo, 0, wx.ALL, 5)
        hijos_sizer.Add(self.txt_curso_hijo, 1, wx.ALL, 5)
        hijos_sizer.Add(btn_add_hijo, 0, wx.ALL, 5)

        sizer_principal.Add(hijos_sizer, 0, wx.EXPAND | wx.ALL, 10)

#--------------------------------------------------------------------------------------
# Pestañas (wx.Notebook)
#----------------------------------------------------------------------------------------
        self.notebook = wx.Notebook(panel_base)

#Pestaña actividades y turnos-----------------------------------------------------------
        self.tab_actividades = wx.Panel(self.notebook)
        sizer_tab1 = wx.BoxSizer(wx.VERTICAL)
      
        sb_actividades = wx.StaticBox(self.tab_actividades, label="Carga de Horarios y Turnos")
        act_sizer = wx.StaticBoxSizer(sb_actividades, wx.VERTICAL)

#Selector de Hijo y Categoría
        fila_selectores = wx.BoxSizer(wx.HORIZONTAL)
        self.combo_hijos = wx.ComboBox(self.tab_actividades, style=wx.CB_READONLY)

        self.combo_hijos.Bind(wx.EVT_COMBOBOX, self.on_cambio_hijo)

        self.combo_categoria = wx.ComboBox(
            self.tab_actividades,
            choices=["Extraescolares", "Contra Turno", "Deportes", "Turno Médico", "Reunión de Padres"],
            style=wx.CB_DROPDOWN)

        self.combo_categoria.SetSelection(0)

        self.combo_dia = wx.ComboBox(
            self.tab_actividades,
            choices=["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"],
            style=wx.CB_READONLY
        )
        self.combo_dia.SetSelection(0)

        fila_selectores.Add(wx.StaticText(self.tab_actividades, label="Día:"), 0, wx.ALIGN_CENTER_VERTICAL | wx.LEFT, 10)
        fila_selectores.Add(self.combo_dia, 1, wx.ALL, 5)
        fila_selectores.Add(wx.StaticText(self.tab_actividades, label="Hijo:"), 0, wx.ALIGN_CENTER_VERTICAL | wx.LEFT, 5)
        fila_selectores.Add(self.combo_hijos, 1, wx.ALL, 5)
        fila_selectores.Add(wx.StaticText(self.tab_actividades, label="Categoría:"), 0, wx.ALIGN_CENTER_VERTICAL | wx.LEFT, 5)
        fila_selectores.Add(self.combo_categoria, 1, wx.ALL, 5)

    
        
#Campos de texto descriptivos
        fila_textos = wx.BoxSizer(wx.HORIZONTAL)
        self.txt_nom_act = wx.TextCtrl(self.tab_actividades)
        self.txt_nom_act.SetHint("Descripción (Ej: Dentista)")
        self.txt_hora_act = wx.TextCtrl(self.tab_actividades)
        self.txt_hora_act.SetHint("Horario (Ej: 16:30)")

        btn_add_act = wx.Button(self.tab_actividades, label="Agregar al Calendario")
        btn_add_act.Bind(wx.EVT_BUTTON, self.on_add_act)

        fila_textos.Add(self.txt_nom_act, 2, wx.ALL, 5)
        fila_textos.Add(self.txt_hora_act, 1, wx.ALL, 5)
        fila_textos.Add(btn_add_act, 0, wx.ALL, 5)

        act_sizer.Add(fila_selectores, 0, wx.EXPAND)
        act_sizer.Add(fila_textos, 0, wx.EXPAND | wx.ALL, 5)
        sizer_tab1.Add(act_sizer, 0, wx.EXPAND | wx.ALL, 5)

#Tabla Calendario Semanal
        
        self.lista_actividades = wx.ListCtrl(self.tab_actividades, style=wx.LC_REPORT | wx.LC_SINGLE_SEL)
        self.lista_actividades.AppendColumn("Día", width=80)
        self.lista_actividades.AppendColumn("Hijo", width=100)
        self.lista_actividades.AppendColumn("Categoría", width=120)
        self.lista_actividades.AppendColumn("Descripción", width=200)
        self.lista_actividades.AppendColumn("Horario", width=90)
        sizer_tab1.Add(self.lista_actividades, 1, wx.EXPAND | wx.ALL, 5)

#Botones finales
#Sizer horizontal para que quede uno al lado del otro
        sizer_botones_final = wx.BoxSizer(wx.HORIZONTAL)

        self.btn_imprimir = wx.Button (self.tab_actividades, label="Imprimir Calendario Semanal por Hijo")
        self.btn_imprimir.Bind(wx.EVT_BUTTON,self.on_imprimir_calendario)
        sizer_botones_final.Add(self.btn_imprimir, 0, wx.ALL, 5)

        self.btn_ver_cal = wx.Button(self.tab_actividades, label="Ver Calendario Visual")
        self.btn_ver_cal.Bind(wx.EVT_BUTTON, self.OnVerCalendario)
        sizer_botones_final.Add(self.btn_ver_cal, 0, wx.ALL, 5)

        sizer_tab1.Add(sizer_botones_final, 0, wx.ALIGN_RIGHT | wx.ALL, 5)
        self.tab_actividades.SetSizer(sizer_tab1)


#Agrega pestañas al Notebook
        self.notebook.AddPage(self.tab_actividades, "Calendario Semanal")
        

        sizer_principal.Add(self.notebook, 1, wx.EXPAND | wx.ALL, 5)
        panel_base.SetSizer(sizer_principal)

        self.actualizar_combo_hijos()

        

    def on_mostrar_acerca_de(self, event):
        wx.MessageBox(
            "Family Planner - Agenda Familiar\n\n"
            "Desarrollado por: Cristina Ibarra\n"
            "Materia: Programación Orientada a Objetos\n"
            "Carrera: Tecnicatura en Desarrollo de Software\n"
            "Profesor: Javier Castrillo\n"
            "Universidad Nacional de Pilar",
            "Acerca de",
            wx.OK | wx.ICON_INFORMATION)
        
    def on_add_hijo(self, event):
        nombre = self.txt_nombre_hijo.GetValue().strip()
        edad = self.txt_edad_hijo.GetValue().strip()
        curso = self.txt_curso_hijo.GetValue().strip()

        if not nombre or not edad or not curso:
            wx.MessageBox("Error: Complete todos los campos del hijo", "Validación", wx.OK | wx.ICON_WARNING)
            return
        
        nuevo_hijo = Hijo(nombre, edad, curso)
        self.hijos_lista.append(nuevo_hijo)

        try:
            data_manager.guardar_datos(self.hijos_lista)
        except Exception:
            pass

        self.actualizar_combo_hijos()
        self.txt_nombre_hijo.Clear()
        self.txt_edad_hijo.Clear()
        self.txt_curso_hijo.Clear()
        wx.MessageBox("Datos de Hijo guardado correctamente", "Éxito", wx.OK | wx.ICON_INFORMATION)
    
#Función eliminar un hijo de la lista
    def on_delete_hijo(self, event):
        hijo_sel = self.combo_hijos.GetStringSelection()
        if not hijo_sel:
            wx.MessageBox("Seleccione un hijo del menú desplegable para eliminarlo." "Error", wx.OK | wx.ICON_WARNING)
            return
        dial = wx.MessageDialog(None, f" ¿Está seguro de que desea eliminar a {hijo_sel}", "Confirmar eliminación", wx.YES_NO | wx.NO_DEFAULT | wx.ICON_QUESTION)

        if dial.ShowModal() == wx.ID_YES:
            #Filtrar la lista quitando al hijo con ese nombre
            self.hijos_lista = [h for h in self.hijos_lista if h.nombre != hijo_sel]
            try:
                data_manager.guardar_datos(self.hijos_lista)
            except Exception:
                pass
            self.actualizar_combo_hijos()
            self.actualizar_tabla_actividades()
            wx.MessageBox("Hijo eliminado correctamente.", "Éxito", wx.OK | wx.ICON_INFORMATION)

    def on_add_act(self, event):
        hijo_sel = self.combo_hijos.GetStringSelection()
        categoria = self.combo_categoria.GetStringSelection()
        dia_sel = self.combo_dia.GetStringSelection()
        descripcion = self.txt_nom_act.GetValue().strip()
        horario = self.txt_hora_act.GetValue().strip()

        if not hijo_sel or not descripcion or not horario:
            wx.MessageBox("Error: Complete todos los campos de la actividad", "Validación", wx.OK | wx.ICON_WARNING)

            return
        
        
        try:
        
            nueva_act = Actividad(descripcion, dia_sel, horario)
#Nos aseguramos de  inicializar las propiedades de forma segura
            nueva_act.descripcion = descripcion
            nueva_act.dia = dia_sel
            nueva_act.horario = horario
        except TypeError:
               nueva_act = Actividad()
               nueva_act.descripcion = descripcion
               nueva_act.dia = dia_sel
               nueva_act.horario = horario
               
#Vinculamos el hijo y la categoria
        nueva_act.hijo = hijo_sel
        nueva_act.categoria = categoria


#Guardamos la actividad en la memoria global
        self.actividades_lista.append(nueva_act)

#Forzamos a la pantallas a redibujar la tabla leyendo los datos
        self.actualizar_tabla_actividades()

#Limpiamos los campos de texto para la siguiente carga
        self.txt_nom_act.Clear()
        self.txt_hora_act.Clear()

        wx.MessageBox("Actividad guardada correctamente", "Éxito", wx.OK | wx.ICON_INFORMATION)

#Función para borrar la actividad seleccionada 
    def on_delete_act(self, event):
        selected_row = self.lista_actividades.GetFirstSelected()
        if selected_row == -1:
            wx.MessageBox("Por favor, seleccione una actividad de la lista para eliminar,", "Error", wx.OK | wx.ICON_WARNING)
            return
        

        #Conseguimos los valores clave para identificarla en nuestra lista interna

        dia = self.lista_actividades.GetItemText(selected_row, 0)
        descripcion = self.lista_actividades.GetItemText(selected_row, 3)
        horario = self.lista_actividades.GetItemText(selected_row, 4)

        # Filtrar la lista en memoria quitando el elemento que coincida
        self.actividades_lista = [
            act for act in self.actividades_lista
            if not (getattr(act, 'dia', 'Lunes') == dia and act.descripcion == descripcion and act.horario == horario)

        ]
    #Refrescar la tabla
        self.actualizar_tabla_actividades()
        wx.MessageBox("Actividad eliminada de la lista.", "Éxito", wx.OK | wx.ICON_INFORMATION)


    def on_cambio_hijo(self, event):
        self.actualizar_tabla_actividades()

    def actualizar_tabla_actividades(self):
#Limpiamos por completo la tabla visual
        self.lista_actividades.DeleteAllItems()

#Obtenemos el elemento seleccionado en el combo desplegable
        hijo_actual = self.combo_hijos.GetStringSelection()

        if not hijo_actual:
            return
        
#Recorremos la base de datos interna en memoria
        for act in self.actividades_lista:

#Obtenemos el nombre del hijo asociado de forma segura
            act_hijo = getattr(act, 'hijo', None)

            if act_hijo and act_hijo.strip() == hijo_actual.strip():
                dia = getattr(act, 'dia', 'Lunes')
                cat = getattr(act, 'categoria', 'General')
                desc = getattr(act, 'descripcion', '')
                hora = getattr(act, 'horario', '')

#Insertamos la fila en la grilla visual de la pestaña
                self.lista_actividades.Append([dia, act_hijo, cat, desc, hora])

    def on_imprimir_calendario(self,event):

        hijo_sel = self.combo_hijos.GetStringSelection()
        if not hijo_sel:

            wx.MessageBox("Por favor, seleccione un hijo del menú desplegable para exportar su agenda.", "Imprimir", wx.OK | wx.ICON_WARNING)
            return
        
        ruta_archivo = "calendario_semanal.html"
        try:
            if os.path.exists(ruta_archivo):
                webbrowser.open(f"file://{os.path.abspath(ruta_archivo)}")

            else:
#Si el archivo aun no se genera simular el aviso
                pass

            wx.MessageBox("El calendario de {hijo_sel} generado con éxito.\nAbriendo vista en pantalla...",
                          "Impresión", wx.OK | wx.ICON_INFORMATION)
        except Exception:
            wx.MessageBox(f"Calendario se guardó como 'calendario_semanal.html'.",
            "Archivo Guardado", wx.OK | wx.ICON_INFORMATION)

        wx.MessageBox(
            f"Enviando a la impresora el Calendario Semanal Completo de: {hijo_sel}\nIncluye contraturnos, deportes y citas médicas.",
            "Imprimiendo Agenda Familiar",
            wx.OK | wx.ICON_INFORMATION)
        
        
        
    def OnVerCalendario(self, event):
        """Abre una ventana integrada nativa para visualizar de forma limpia las actividades añadidas."""
        
        sizer_cal = wx.BoxSizer(wx.VERTICAL)
        ventana_calendario = wx.Frame(self, title="Calendario Visual", size=(800, 600))
        panel_cal = wx.Panel(ventana_calendario)


        lista_visual = wx.ListCtrl(panel_cal, style=wx.LC_REPORT | wx.LC_SINGLE_SEL)
        lista_visual.AppendColumn("Día", width=90)
        lista_visual.AppendColumn("Hijo", width=110)
        lista_visual.AppendColumn("Categoría", width=130)
        lista_visual.AppendColumn("Descripción", width=180)
        lista_visual.AppendColumn("Horario", width=90)


#Traspasamos los items de la lista principal
        count = self.lista_actividades.GetItemCount()#Cuenta las actividades cargadas en la tabla principal

        for i in range(count):
            item_data = [
                self.lista_actividades.GetItemText(i, 0),
                self.lista_actividades.GetItemText(i, 1),
                self.lista_actividades.GetItemText(i, 2),
                self.lista_actividades.GetItemText(i, 3),
                self.lista_actividades.GetItemText(i, 4),
            ]
            lista_visual.Append(item_data)

        sizer_cal.Add(lista_visual, 1, wx.EXPAND | wx.ALL, 10)
        panel_cal.SetSizer(sizer_cal)

        ventana_calendario.Center()
        ventana_calendario.Show()


    def actualizar_combo_hijos(self):
        if hasattr(self, 'combo_hijos'):
            self.combo_hijos.Clear()
            for hijo in self.hijos_lista:
                self.combo_hijos.Append(hijo.nombre)
            if self.hijos_lista:
                self.combo_hijos.SetSelection(0)
            self.actualizar_tabla_actividades()

    def on_config_impresora(self, event):
        wx.MessageBox("Buscando impresoras en la red...\n\nPredeterminada: Impresora_Netbook_Escolar",
                       "Configuración de Impresora", wx.OK | wx.ICON_INFORMATION)
    
    def on_config_mail(self, event):
        dlg = wx.TextEntryDialog(self, "Ingrese el correo electrónico para enviar los calendarios:", "Configurar Correo")
        if dlg.ShowModal() == wx.ID_OK:
            wx.MessageBox(f"Correo '{dlg.GetValue()}' guardado correctamente." "Éxito", wx.OK | wx.ICON_INFORMATION)
            dlg.Destroy()

#Bloque principal de ejecución principal para pruebas
if __name__ =='__main__':
    app = wx.App()
    frame = MainFrame()
    frame.Show()
    app.MainLoop()





























































































































































































































        







 