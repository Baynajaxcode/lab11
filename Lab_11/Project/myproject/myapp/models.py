from django.db import models

class Person(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    date = models.DateTimeField(auto_now_add=True)  # ต้องเป็นแบบนี้

    def __str__(self):
        return self.name