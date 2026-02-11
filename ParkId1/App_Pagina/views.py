from django.shortcuts import render, redirect
from django.contrib.auth import logout

# Create your views here.
def IniciarSesion(request):
    return render(request,'App_Pagina/IniciarSesion.html')

def PanelControl(request):
    return render(request,'App_Pagina/PanelControl.html')

def Reportes(request):
    return render(request,'App_Pagina/Reportes.html')

def ZonaParqueo(request):
    return render(request,'App_Pagina/ZonaParqueo.html')

def Acceso_qr(request):
    return render(request,'App_Pagina/Acceso_qr.html')

def GestionUsuarios(request):
    return render(request,'App_Pagina/GestionUsuarios.html')

def panel_control_usu(request):
    return render(request,'App_Pagina/panel_control_usu.html')

def Membresias(request):
    return render(request,'App_Pagina/Membresias.html')

def MembresiaPersonalizadas(request):
    return render(request,'App_Pagina/MembresiaPersonalizadas.html')

def Metodospago(request):
    return render(request,'App_Pagina/Metodospago.html')

def Cancelar(request):
    return render(request,'App_Pagina/Cancelar.html')

def HistorialPago(request):
    return render(request,'App_Pagina/HistorialPago.html')

def Creacuenta(request):
    return render(request,'App_Pagina/Creacuenta.html')

def OlvidoContraseña(request):
    return render(request,'App_Pagina/OlvidoContraseña.html')

def modificar_informacion_usu(request):
    return render(request,'App_Pagina/modificar_informacion_usu.html')

def Membresias2(request):
    return render(request,'App_Pagina/Membresias2.html')

def MembresiaPersonalizadas2(request):
    return render(request,'App_Pagina/MembresiaPersonalizadas2.html')

