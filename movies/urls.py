from django.urls import path, include
from . import views


urlpatterns = [
    path('movies/', views.MovieCreateListView.as_view(), name='movies-create-list'),
    path('movies/<int:pk>/', views.MovieRetrieveUpdateDestroyView.as_view(), name='movies-detail-view'),
    path('movies/stats/', views.MovieStatsViews.as_view(), name='movie_stats_view'),
]
