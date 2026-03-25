from django.urls import path, include
from . import views


urlpatterns = [
    path('reviews/', views.ReviewsCreateListView.as_view(), name='reviews-create-list'),
    path('reviews/ <int:pk>/', views.ReviewRetrieveUpdateDestroyView.as_view(), name='reviews-detail-view'),
]
