
from rest_framework import generics
from genres.models import Genre
from genres.serializers import GenreSerializer
from rest_framework.permissions import IsAuthenticated 
from app.permissions import GlobalDeFaultPermission

class GenreCreateListView(generics.ListCreateAPIView):
    permission_classes = (IsAuthenticated, GlobalDeFaultPermission,)
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer

   
class GenreRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
     permission_classes = (IsAuthenticated, GlobalDeFaultPermission,)
     queryset = Genre.objects.all()
     serializer_class = GenreSerializer

