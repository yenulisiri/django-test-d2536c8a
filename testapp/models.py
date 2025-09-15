from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator

class Calculation(models.Model):
    """
    Represents a single calculation operation.
    """
    num1 = models.FloatField()
    num2 = models.FloatField()
    operation = models.CharField(max_length=10, choices=[
        ('add', 'Addition'),
        ('sub', 'Subtraction'),
        ('mul', 'Multiplication'),
        ('div', 'Division'),
    ])
    result = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.num1} {self.operation} {self.num2} = {self.result}"

    def clean(self):
      """
      Validates the model data.
      Specifically, prevents division by zero.
      """
      if self.operation == 'div' and self.num2 == 0:
        raise models.ValidationError("Division by zero is not allowed.")