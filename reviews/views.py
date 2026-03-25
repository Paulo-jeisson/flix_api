from rest_framework import generics
from reviews.models import Review
from reviews.serializer import ReviewSerializer
from rest_framework.permissions import IsAuthenticated
from app.permissions import GlobalDeFaultPermission

class ReviewsCreateListView(generics.ListCreateAPIView):
    permission_classes = (IsAuthenticated, GlobalDeFaultPermission,)
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    
    
class ReviewRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = (IsAuthenticated, GlobalDeFaultPermission,)
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    
    