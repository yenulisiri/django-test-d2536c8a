from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation

class CalculationSerializer(serializers.ModelSerializer):
    """
    Serializer for the Calculation model.
    """
    class Meta:
        model = Calculation
        fields = ['id', 'num1', 'num2', 'operation', 'result', 'timestamp']
        read_only_fields = ['id', 'result', 'timestamp']

    def validate(self, data):
        """
        Validates the input data.
        """
        num1 = data.get('num1')
        num2 = data.get('num2')
        operation = data.get('operation')

        if num1 is None or num2 is None or operation is None:
            raise serializers.ValidationError("All fields (num1, num2, operation) are required.")

        if operation == 'div' and num2 == 0:
            raise serializers.ValidationError("Division by zero is not allowed.")

        return data