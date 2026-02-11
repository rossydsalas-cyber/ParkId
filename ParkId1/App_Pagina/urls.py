from django.urls import path
from . import views


urlpatterns = [
    path('', views.IniciarSesion, name= 'App_Pagina/IniciarSesion.html'),
    path('PanelControl/', views.PanelControl, name= 'App_Pagina/PanelControl.html'),
    path('Reportes/', views.Reportes, name= 'App_Pagina/Reportes.html'),
    path('ZonaParqueo/', views.ZonaParqueo, name= 'App_Pagina/ZonaParqueo.html'),
    path('Acceso_qr/', views.Acceso_qr, name= 'App_Pagina/Acceso_qr.html'),
    path('GestionUsuarios/', views.GestionUsuarios, name= 'App_Pagina/GestionUsuarios.html'),
    path('panel_control_usu/', views.panel_control_usu, name= 'App_Pagina/panel_control_usu.html'),
    path('Membresias/', views.Membresias, name= 'App_Pagina/Membresias.html'),
    path('MembresiaPersonalizadas/', views.MembresiaPersonalizadas, name= 'App_Pagina/MembresiaPersonalizadas.html'),
    path('Metodospago/', views.Metodospago, name= 'App_Pagina/Metodospago.html'),
    path('Cancelar/', views.Cancelar, name= 'App_Pagina/Cancelar.html'),
    path('HistorialPago/', views.HistorialPago, name= 'App_Pagina/HistorialPago.html'),
    path('Creacuenta/', views.Creacuenta, name= 'App_Pagina/Creacuenta.html'),
    path('OlvidoContraseña/', views.OlvidoContraseña, name= 'App_Pagina/OlvidoContraseña.html'),
    path('modificar_informacion_usu/', views.modificar_informacion_usu, name= 'App_Pagina/modificar_informacion_usu.html'),
    path('Membresias2/', views.Membresias2, name= 'App_Pagina/Membresias2.html'),
    path('MembresiaPersonalizadas2/', views.MembresiaPersonalizadas2, name= 'App_Pagina/MembresiaPersonalizadas2.html'),
]