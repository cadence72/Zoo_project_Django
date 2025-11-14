"""
URL configuration for zoo project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.display_landing,name="Mysore zoo"),
    path('tiger/',views.display_tiger,name="display_tiger"),
    path('lion/',views.display_lion,name="display_lion"),
    path('monkey/',views.display_monkey,name="display_monkey"),
    path('snake/',views.display_snake,name="display_snake"),
    path('bird/',views.display_bird,name="display_bird"),
    path('crocodile/',views.display_crocodile,name="display_crocodile"),
    path('giraffe/',views.display_giraffe,name="display_giraffe"),
    path('api/tiger',views.tiger_data,name='tiger_data'),
    path('api/lion',views.lion_data,name='lion_data'),
    path('api/monkey',views.monkey_data,name='monkey_data'),
    path('api/snake',views.snake_data,name='snake_data'),
    path('api/parrot',views.parrot_data,name='parrot_data'),
    path('login/',views.login,name='login')

]
