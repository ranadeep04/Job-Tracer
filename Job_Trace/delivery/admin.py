from django.contrib import admin

from .models import Customer,Job,SavedJob,AppliedJob

# Register your models here.
admin.site.register(Customer)
admin.site.register(Job)
admin.site.register(SavedJob)
admin.site.register(AppliedJob)

