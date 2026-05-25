from django.db import models
from django.contrib.auth.models import User


class Exercises(models.Model):
    categories = [
        (1, 'Силовые'),
        (2, 'Кардио'),
        (3, 'Функциональные'),
        (4, 'Гибкость')
    ]
    groups = [
        (1, 'Грудь'),
        (2, 'Спина'),
        (3, 'Ноги'),
        (4, 'Руки')
    ]
    name = models.CharField(max_length=100)
    description = models.TextField(null=True)
    category = models.IntegerField(choices=categories)
    muscle_group = models.IntegerField(choices=groups)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.name


class Workouts(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title



class WorkoutExercises(models.Model):
    workout = models.ForeignKey(Workouts, on_delete=models.CASCADE)
    exercise = models.ForeignKey(Exercises, on_delete=models.CASCADE)
    reps = models.PositiveIntegerField(null=True, blank=True)
    sets = models.PositiveIntegerField(null=True, blank=True)
    weight = models.DecimalField(null=True, blank=True, max_digits=5, decimal_places=2)

    def __str__(self):
        return f'{self.workout}: {self.exercise} x {self.reps} x {self.sets} with {self.weight}kg'


class WorkoutLog(models.Model):
    workout = models.ForeignKey(Workouts, on_delete=models.CASCADE)
    datetime = models.DateTimeField(auto_now=False, auto_now_add=False)
    is_done = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.workout} at {self.datetime}'


