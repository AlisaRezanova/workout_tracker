from collections import defaultdict

from rest_framework import serializers
from .models import Workouts, WorkoutLog, WorkoutExercises, Exercises


class WorkoutSerializer(serializers.ModelSerializer):
    user = serializers.HiddenField(default=serializers.CurrentUserDefault())
    class Meta:
        model = Workouts
        fields = ('__all__')

class WorkoutLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = WorkoutLog
        fields = ('__all__')

class WorkoutExercisesSerializer(serializers.ModelSerializer):
    class Meta:
        model = WorkoutExercises
        fields = ('__all__')

class ExercisesSerializer(serializers.ModelSerializer):
    user = serializers.HiddenField(default=serializers.CurrentUserDefault())
    class Meta:
        model = Exercises
        fields = ('__all__')



