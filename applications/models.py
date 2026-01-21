from django.db import models
class Applicant(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    position = models.CharField(max_length=100)
    applied_on = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.position}"
