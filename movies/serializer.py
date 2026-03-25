from django.db.models import Avg
from rest_framework import serializers
from movies.models import Movie
from genres.serializers import GenreSerializer
from actors.serializers import ActorSerializer


class MovieModelSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Movie
        fields = '__all__'

    def validate_release_date(self, value):
        if value.year < 1990:
            raise serializers.ValidationError('A data de lançamento não pode ser anterior a 1990')
        return value
    
    def validate_resume(self, value):
        if len(value) > 10:
            raise serializers.ValidationError('não aceito mais que 10 caracteres.')
        return value
    
    def validate_title(self, value):
        if value == 'paulo':
            raise serializers.ValidationError('não pode ter title com esse nome')
        return value
    
class MovieListDetailSerializer(serializers.ModelSerializer):
    actors = ActorSerializer(many=True)
    genre = GenreSerializer()
    rate = serializers.SerializerMethodField(method_name='get_rate')

    class Meta:
        model = Movie
        fields = ['id', 'title', 'genre', 'actors',
                  'release_date', 'rate', 'resume'
                ]
        
    def get_rate(self, obj):
        rate = obj.reviews.aggregate(Avg('stars'))['stars__avg']
    
        if rate:
            return round(rate,1)
        return None
    
    