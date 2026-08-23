from django.db import models

# Create your models here.
class Employee(models.Model):
    empno=models.IntegerField(primary_key=True)
    ename=models.CharField(max_length=25)
    salary=models.FloatField()
    job=models.CharField(max_length=20)
    class Meta:
        db_table="emp"
        