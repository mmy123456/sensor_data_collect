from django.contrib import admin
from django.urls import path
from django.http import HttpResponseRedirect

admin.site.index = lambda request, extra_context=None: HttpResponseRedirect('/admin/sensor/sensor/')

urlpatterns = [
    path('admin/', admin.site.urls),
]
