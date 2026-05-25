from django.contrib import admin
from django.urls import path, include
from .views import *


urlpatterns = [
    path('exercises/', ExercisesList.as_view()),
    path('exercises/<int:pk>', ExercisesDetail.as_view()),

    path('workout/', WorkoutList.as_view()),
    path('workout/<int:pk>', WorkoutDetail.as_view()),

    path('workoutlog/', WorkoutLogList.as_view()),
    path('workoutlog/<int:pk>', WorkoutLogDetail.as_view()),

    path('workoutex/', WorkoutExercisesList.as_view()),
    path('workoutex/<int:pk>', WorkoutExercisesDetail.as_view()),
]