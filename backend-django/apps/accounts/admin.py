from django.contrib import admin
from .models import Student

class StudentAdmin(admin.ModelAdmin):
    list_display = ("username","email","created_at")    
    search_fields = ("username","email")

admin.site.register(Student,StudentAdmin)