from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from rest_framework import status


class UserTests(APITestCase):

    def setUp(self):
        self.user1 = User.objects.create_user(username='logout_user', password='123')
        self.user2 = User.objects.create_user(username='login_user', password='123')

    def test_authorization(self):
        url = '/api/users/'
        response = self.client.post(url, {"username":'test_auth_user', "password":'123', "password2":'123'}, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_login(self):
        url = '/api/token/'
        response = self.client.post(url, {"username": "login_user", "password": "123"}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_logout(self):
        url = '/api/token/blacklist/'
        login_resp = self.client.post('/api/token/', {"username": "logout_user", "password": "123"}, format='json')
        refresh_code = login_resp.data['refresh']
        response = self.client.post(url, {"refresh": refresh_code}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
