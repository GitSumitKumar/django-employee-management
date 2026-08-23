"""
URL configuration for pr15 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from app.views import createemp_home, home
from app.views import createemp, listemployees
from app.views import updateempview
from app.views import editempview
from app.views import deleteempview


urlpatterns = [

    path('admin/', admin.site.urls),

    path('emphome/', createemp_home),

    path('home/', home),

    path('create/', createemp),

    path('listemp/', listemployees),

    path('updateemp/', updateempview),

    path('editemp/<int:empno>/', editempview),

    path('delemp/<int:empno>/', deleteempview),

]