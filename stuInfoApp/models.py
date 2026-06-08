from django.db import models

# Create your models here.
class stuModel(models.Model):
    stu_name = models.CharField(max_length=100,null=True)
    stu_age = models.PositiveIntegerField(null=True)
    stu_dept = models.CharField(max_length=30,null=True)

    def __str__(self):
        return self.stu_name