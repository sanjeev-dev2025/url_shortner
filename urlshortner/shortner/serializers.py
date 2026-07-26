from shortner.models import ShortUrl
from rest_framework import serializers
import string
import secrets
def generate_short_code(length=7):
    characters = string.ascii_letters + string.digits
    return "".join(secrets.choice(characters) for _ in range(length))
class ShortUrlSerializer(serializers.ModelSerializer):
    class Meta:
        model = ShortUrl
        fields ='__all__'
        read_only_fields=['short_url']
    def create(self, validated_data):
        code = generate_short_code()

        while ShortUrl.objects.filter(short_url=code).exists():
            code = generate_short_code()

        validated_data["short_url"] = code

        return ShortUrl.objects.create(**validated_data)
    def update(self,instance,validated_data):
        instance.original_url=validated_data.get('original_url',instance.original_url)
        instance.short_url=validated_data.get('short_url',instance.short_url)
        instance.count=validated_data.get('count',instance.count)  
        instance.save()   
        return instance 
        