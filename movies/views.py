from django.db.models import Count, Avg
from rest_framework import generics, views, response, status
from movies.models import Movie
from movies.serializer import MovieModelSerializer, MovieListDetailSerializer
from rest_framework.permissions import IsAuthenticated
from app.permissions import GlobalDeFaultPermission
from reviews.models import Review

class MovieCreateListView(generics.ListCreateAPIView):
    permission_classes = (IsAuthenticated, GlobalDeFaultPermission,)
    queryset = Movie.objects.all()

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return MovieListDetailSerializer
        return MovieModelSerializer
    
class MovieRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = (IsAuthenticated, GlobalDeFaultPermission,)
    queryset = Movie.objects.all()
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return MovieListDetailSerializer
        return MovieModelSerializer

class MovieStatsViews(views.APIView):
     permission_classes = (IsAuthenticated, GlobalDeFaultPermission,)
     queryset = Movie.objects.all()
     
     def get(self, request):
         total_movie = self.queryset.count()
         movies_by_genre = self.queryset.values('genre__name').annotate(count=Count('id')) 
         total_reviews = Review.objects.count()
         average_stars = Review.objects.aggregate(average_stars=Avg('stars'))['average_stars']
         
         return response.Response(data={
             'total_movie': total_movie,
             'movies_by_genre': movies_by_genre,
             'total_reviews': total_reviews,
             'average_stars': round(average_stars, 1) if average_stars else 0,
         }, status=status.HTTP_200_OK)






