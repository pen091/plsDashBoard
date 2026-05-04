from django.db import models

# Create your models here.

#from django.db import models

class Meeting(models.Model):
    title = models.CharField(max_length=200)
    date = models.DateTimeField(auto_now_add=True)
    secretary_name = models.CharField(max_length=100)
    discussions = models.TextField()
    ideas = models.TextField()
    solutions = models.TextField()

    def __str__(self):
        return f"{self.title} - {self.date.strftime('%Y-%m-%d')}"
