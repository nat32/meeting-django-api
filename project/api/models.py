from django.db import models

# Create your models here.

class Meeting(models.Model):
    title = models.CharField(max_length=100)
    date = models.DateTimeField()
    duration = models.IntegerField()
    place = models.CharField(max_length=100)

    def __string__(self):
        return f'{self.title} meeting is in {self.place} on {self.date} {self.hour}'