from django.db import models
from django.conf  import settings
# Create your models here.
class ShortUrl(models.Model):
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='short_url')
    original_url=models.URLField()
    short_url=models.CharField(max_length=10,unique=True)  
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    count=models.IntegerField(default=0)   

    def __str__(self):
        return f"{self.user} - {self.original_url}"  
