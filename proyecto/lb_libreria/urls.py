from django.urls import path
from .views import (
    home_view,
    validar_usuario,
    dashboard_view,
    logout_view,
    usuario_view,
    detalle_permisos_view,
    roles_view,
    detalle_roles_view,
    configuracion_view,
)

urlpatterns = [
    path('inicio/', home_view, name='home'),
    path('validar/', validar_usuario, name='validar_usuario'),
    path('inicio_panel/', dashboard_view, name='inicio_panel'),
    path('logout/', logout_view, name='logout'),
    path('usuario/', usuario_view, name='usuario'),
    path('detalle_permisos/', detalle_permisos_view, name='detalle_permisos'),
    path('roles/', roles_view, name='roles'),
    path('detalle_roles/', detalle_roles_view, name='detalle_roles'),
    path('configuracion/', configuracion_view, name='configuracion'),
]
