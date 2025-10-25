from django.contrib import admin
from . models import CkUsers,ClientDetails,FileDetails,FileProgress
# Register your models here.


admin.site.register(CkUsers)
admin.site.register(ClientDetails)
admin.site.register(FileDetails)
admin.site.register(FileProgress)