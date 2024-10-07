from django.db import models

class Example(models.Model):
	id = models.IntegerField()
		
	def __str__(self):
		return str(self.id)
	