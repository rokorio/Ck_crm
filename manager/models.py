from django.db import models

# Create your models here.
class CkUsers(models.Model):
    staff_name=models.CharField(max_length=11)
    staff_department=models.CharField(max_length=10)
    staff_contact=models.CharField()
    password=models.CharField()


    def __str__(self):
        return f'{self.staff_name}'
 
class FileDetails(models.Model):
    file_name=models.CharField()
    client_name=models.CharField()
    client_contact=models.CharField()
    source_file=models.CharField()
    fee_file=models.CharField()


    def __str__(self):
        return f'{self.file_name}'
    

class ClientDetails(models.Model):
    client_name=models.CharField()
    client_location=models.CharField()
    client_contacts=models.CharField()
    clients_email=models.EmailField(null=True)
    file_brought=models.ForeignKey(FileDetails, on_delete=models.CASCADE)
    file_progress=models

    def __str__(self):
        return f'{self.client_name}'

class FileProgress(models.Model):
    file_name=models.ForeignKey(FileDetails,on_delete=models.CASCADE)
    file_update=models.CharField()
    file_date_update=models.DateTimeField(auto_now_add=True)

    def  __str__(self):
        return f" file name :{self.file_name}  file update:{self.file_update}  updated on :{self.file_date_update}"