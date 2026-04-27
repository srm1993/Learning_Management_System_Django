from django.contrib import admin

# Register your models here.
from .models import user_master,branch,semester,video

admin.site.register(user_master)
admin.site.register(branch)
admin.site.register(semester)
admin.site.register(video)