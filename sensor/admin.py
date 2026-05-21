from django.contrib import admin
from django import forms
from .models import SensorCategory, Sensor, AlertMethod, AlertRule


class AlertRuleForm(forms.ModelForm):
    class Meta:
        model = AlertRule
        fields = '__all__'
        widgets = {
            'notify_methods': forms.CheckboxSelectMultiple,
        }


@admin.register(SensorCategory)
class SensorCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'description', 'created_at']
    search_fields = ['name']


@admin.register(Sensor)
class SensorAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'unit', 'location', 'status', 'created_at', 'updated_at']
    list_filter = ['category', 'status']
    search_fields = ['name', 'location']
    list_editable = ['status']
    autocomplete_fields = ['category']


@admin.register(AlertMethod)
class AlertMethodAdmin(admin.ModelAdmin):
    list_display = ['name', 'code']
    search_fields = ['name', 'code']


@admin.register(AlertRule)
class AlertRuleAdmin(admin.ModelAdmin):
    form = AlertRuleForm
    list_display = ['name', 'sensor', 'threshold_min', 'threshold_max', 'enabled', 'created_at']
    list_filter = ['enabled', 'notify_methods']
    search_fields = ['name', 'sensor__name']
    list_editable = ['enabled']
    autocomplete_fields = ['sensor']
