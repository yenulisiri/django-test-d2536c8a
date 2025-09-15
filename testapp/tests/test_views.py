from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculation1 = Calculation.objects.create(num1=5.0, num2=3.0, operation='add', result=8.0)
        self.calculation2 = Calculation.objects.create(num1=10.0, num2=2.0, operation='div', result=5.0)
    
    def test_get_endpoint(self):
        url = reverse('calculation-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

    def test_get_detail_endpoint(self):
        url = reverse('calculation-detail', args=[self.calculation1.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['num1'], 5.0)

    def test_post_endpoint_addition(self):
        url = reverse('calculation-list')
        data = {'num1': 5.0, 'num2': 7.0, 'operation': 'add'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 12.0)

    def test_post_endpoint_subtraction_positive(self):
        url = reverse('calculation-list')
        data = {'num1': 10.5, 'num2': 5.2, 'operation': 'sub'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertAlmostEqual(response.data['result'], 5.3)
        self.assertEqual(Calculation.objects.count(), 3)
        calculation = Calculation.objects.last()
        self.assertAlmostEqual(calculation.result, 5.3)

    def test_post_endpoint_subtraction_negative(self):
        url = reverse('calculation-list')
        data = {'num1': -10.5, 'num2': -5.2, 'operation': 'sub'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertAlmostEqual(response.data['result'], -5.3)
        self.assertEqual(Calculation.objects.count(), 3)
        calculation = Calculation.objects.last()
        self.assertAlmostEqual(calculation.result, -5.3)

    def test_post_endpoint_subtraction_invalid_operand(self):
        url = reverse('calculation-list')
        data = {'num1': 'abc', 'num2': 5.2, 'operation': 'sub'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)
        self.assertEqual(Calculation.objects.count(), 2)

    def test_post_endpoint_multiplication_positive(self):
        url = reverse('calculation-list')
        data = {'num1': 2.5, 'num2': 4.0, 'operation': 'mul'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 10.0)
        self.assertEqual(Calculation.objects.count(), 3)
        calculation = Calculation.objects.last()
        self.assertEqual(calculation.result, 10.0)

    def test_post_endpoint_multiplication_positive_negative(self):
        url = reverse('calculation-list')
        data = {'num1': 3.0, 'num2': -2.0, 'operation': 'mul'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -6.0)
        self.assertEqual(Calculation.objects.count(), 3)
        calculation = Calculation.objects.last()
        self.assertEqual(calculation.result, -6.0)

    def test_post_endpoint_multiplication_invalid_float1(self):
        url = reverse('calculation-list')
        data = {'num1': 'abc', 'num2': 5.0, 'operation': 'mul'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)
        self.assertEqual(Calculation.objects.count(), 2)

    def test_post_endpoint_addition_non_numeric_input(self):
        url = reverse('calculation-list')
        data = {'num1': 'abc', 'num2': 5, 'operation': 'add'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

    def test_post_endpoint_division(self):
        url = reverse('calculation-list')
        data = {'num1': 10.0, 'num2': 4.0, 'operation': 'div'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 2.5)

    def test_post_endpoint_division_by_zero(self):
        url = reverse('calculation-list')
        data = {'num1': 10, 'num2': 0, 'operation': 'div'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('non_field_errors', response.data)

    def test_put_endpoint(self):
        url = reverse('calculation-detail', args=[self.calculation1.pk])
        data = {'num1': 6.0, 'num2': 2.0, 'operation': 'mul'}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 12.0)

    def test_put_endpoint_division_by_zero(self):
        url = reverse('calculation-detail', args=[self.calculation1.pk])
        data = {'num1': 10, 'num2': 0, 'operation': 'div'}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('non_field_errors', response.data)

    def test_delete_endpoint(self):
        url = reverse('calculation-detail', args=[self.calculation1.pk])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 1)