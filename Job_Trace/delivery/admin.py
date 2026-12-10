from django.contrib import admin

from .models import Customer,Job,SavedJob,AppliedJob

@admin.register(AppliedJob)
class AppliedJobAdmin(admin.ModelAdmin):
    list_display = ('customer', 'job', 'applied_at')
    readonly_fields = ('applied_at',)
# Register your models here.
admin.site.register(Customer)
admin.site.register(Job)
admin.site.register(SavedJob)


