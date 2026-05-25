from django.contrib import admin
from .models import Exercises, Workouts, WorkoutExercises, WorkoutLog


admin.site.register(Exercises)
admin.site.register(Workouts)
admin.site.register(WorkoutExercises)
admin.site.register(WorkoutLog)