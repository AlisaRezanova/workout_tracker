from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from rest_framework import status
from workout.models import Workouts, Exercises


class WorkoutTests(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='test_user',
            password='test'
        )
        self.workout = Workouts.objects.create(user=self.user, title="TestWorkout2")
        self.exercises = Exercises.objects.create(user=self.user, name="Ягодичный мостик", category=1, muscle_group=3)

    def test_create_workout(self):
        url = '/api/workouts/workout/'
        self.client.force_authenticate(user=self.user)
        response = self.client.post(url, {"title": "TestWorkout1"}, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_create_exercises(self):
        url = '/api/workouts/exercises/'
        self.client.force_authenticate(user=self.user)
        response = self.client.post(url, {"name": "Тяга верхнего блока", "category": 1, "muscle_group": 2}, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_create_workout_exercises(self):
        url = '/api/workouts/workoutex/'
        self.client.force_authenticate(user=self.user)
        response = self.client.post(url, {"workout":self.workout.id, "exercise":self.exercises.id, "weight":10}, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_create_workout_log(self):
        url = '/api/workouts/workoutlog/'
        self.client.force_authenticate(user=self.user)
        response = self.client.post(url, {"workout":self.workout.id, "datetime":'2025-01-01', "is_done":True}, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_unlogin_check(self):
        url = '/api/workouts/workout/'
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_get_list_of_exercises(self):
        url='/api/workouts/exercises/'
        self.client.force_authenticate(user=self.user)
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)




