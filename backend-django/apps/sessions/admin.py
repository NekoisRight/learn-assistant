from django.contrib import admin
from .models import Session, Message

class MessageInline(admin.TabularInline):
    model = Message
    extra = 0
    fields = ("role", "content")

class SessionAdmin(admin.ModelAdmin):
    list_display = ("id", "student", "article", "scene", "status", "updated_at")
    list_filter = ("status",)
    inlines = (MessageInline,)

admin.site.register(Session, SessionAdmin)
admin.site.register(Message)