from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from myApp.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', indexPage, name='home'),

# faculty
    
    path('faculty/', facultyPage, name='faculty'),
    path('faculty-add', facultyAddPage, name='facultyAdd'),
    path('faculty-edit/<int:id>', facultyEditPage, name='facultyEdit'),
    path('faculty-delete/<int:id>', facultyDelete, name='facultyDelete'),

# dept
    
    path('dept/', deptPage, name='dept'),
    path('dept-add', deptAddPage, name='deptEdit'),
    path('dept-edit/<int:id>', deptEditPage, name='deptEdit'),
    path('dept-delete/<int:id>', deptDelete, name='deptDelete'),
    path('faculty-delete/<int:id>', facultyDelete, name='facultyDelete'),

# sub
    
    path('sub/', subPage, name='sub'),
    path('sub-add', subAddPage, name='subEdit'),
    path('sub-edit/<int:id>', subEditPage, name='subEdit'),
    path('sub-delete/<int:id>', subDelete, name='subDelete'),

# std
    
    path('std/', stdPage, name='std'),
    path('std-add', stdAddPage, name='stdEdit'),
    path('std-edit/<int:id>', stdEditPage, name='stdEdit'),
    path('std-delete/<int:id>', stdDelete, name='stdDelete'),

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
