from django.shortcuts import render
from .serializers import WorkoutLogSerializer, WorkoutSerializer, WorkoutExercisesSerializer, ExercisesSerializer
from rest_framework import generics
from .models import Workouts, WorkoutExercises, WorkoutLog, Exercises
from rest_framework.permissions import IsAuthenticated


class WorkoutList(generics.ListCreateAPIView):
    serializer_class = WorkoutSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        queryset = Workouts.objects.filter(user=self.request.user)
        title = self.request.query_params.get('title')
        if title is not None:
            queryset = queryset.filter(title=title)
        return queryset


class WorkoutDetail(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = WorkoutSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        queryset = Workouts.objects.filter(user=self.request.user)
        return queryset

class WorkoutLogList(generics.ListCreateAPIView):
    serializer_class = WorkoutLogSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        queryset = WorkoutLog.objects.all()
        item = self.request.query_params.get('workout')
        if item is not None:
            queryset = queryset.filter(workout=item)
        return queryset

class WorkoutLogDetail(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = WorkoutLogSerializer
    permission_classes = [IsAuthenticated]
    queryset = WorkoutLog.objects.all()

class WorkoutExercisesList(generics.ListCreateAPIView):
    serializer_class = WorkoutExercisesSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        queryset = WorkoutExercises.objects.all()
        item = self.request.query_params.get('workout')
        if item is not None:
            queryset = queryset.filter(workout=item)
        return queryset

class WorkoutExercisesDetail(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = WorkoutExercisesSerializer
    permission_classes = [IsAuthenticated]
    queryset = WorkoutExercises.objects.all()

class ExercisesList(generics.ListCreateAPIView):
    serializer_class = ExercisesSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        queryset = Exercises.objects.filter(user=self.request.user)
        item = self.request.query_params.get('name')
        if item is not None:
            queryset = queryset.filter(name=item)
        return queryset


class ExercisesDetail(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ExercisesSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        queryset = Exercises.objects.filter(user=self.request.user)
        return queryset


