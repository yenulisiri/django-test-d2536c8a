from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculation
from .serializers import CalculationSerializer

class CalculationAPIView(APIView):
    """
    API View for performing calculations.
    """
    def post(self, request):
        """
        Performs a calculation based on the provided data.
        """
        serializer = CalculationSerializer(data=request.data)
        if serializer.is_valid():
            num1 = serializer.validated_data['num1']
            num2 = serializer.validated_data['num2']
            operation = serializer.validated_data['operation']

            try:
                if operation == 'add':
                    result = num1 + num2
                elif operation == 'sub':
                    result = num1 - num2
                elif operation == 'mul':
                    result = num1 * num2
                elif operation == 'div':
                    if num2 == 0:
                         return Response({"error": "Division by zero is not allowed."}, status=status.HTTP_400_BAD_REQUEST)
                    result = num1 / num2
                else:
                    return Response({"error": "Invalid operation."}, status=status.HTTP_400_BAD_REQUEST)

                serializer.validated_data['result'] = result
                serializer.save(result=result)

                return Response(serializer.data, status=status.HTTP_201_CREATED)

            except ValueError as e:
                return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request):
        """
        Retrieves a list of all calculations.
        """
        calculations = Calculation.objects.all()
        serializer = CalculationSerializer(calculations, many=True)
        return Response(serializer.data)

class CalculationDetailAPIView(APIView):
    """
    API view to retrieve, update, or delete a single Calculation instance.
    """
    def get_object(self, pk):
        """
        Helper method to get a Calculation object by primary key.
        """
        try:
            return Calculation.objects.get(pk=pk)
        except Calculation.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)

    def get(self, request, pk):
        """
        Retrieves a single Calculation instance.
        """
        calculation = self.get_object(pk)
        serializer = CalculationSerializer(calculation)
        return Response(serializer.data)

    def put(self, request, pk):
        """
        Updates a single Calculation instance.
        """
        calculation = self.get_object(pk)
        serializer = CalculationSerializer(calculation, data=request.data)
        if serializer.is_valid():
            num1 = serializer.validated_data['num1']
            num2 = serializer.validated_data['num2']
            operation = serializer.validated_data['operation']

            try:
                if operation == 'add':
                    result = num1 + num2
                elif operation == 'sub':
                    result = num1 - num2
                elif operation == 'mul':
                    result = num1 * num2
                elif operation == 'div':
                    if num2 == 0:
                         return Response({"error": "Division by zero is not allowed."}, status=status.HTTP_400_BAD_REQUEST)
                    result = num1 / num2
                else:
                    return Response({"error": "Invalid operation."}, status=status.HTTP_400_BAD_REQUEST)

                serializer.validated_data['result'] = result
                serializer.save(result=result)
                return Response(serializer.data)
            except ValueError as e:
                return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        """
        Deletes a single Calculation instance.
        """
        calculation = self.get_object(pk)
        calculation.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)