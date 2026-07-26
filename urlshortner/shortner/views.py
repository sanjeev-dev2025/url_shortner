from django.http.response import Http404
from rest_framework.permissions import AllowAny
from django.shortcuts import render
from rest_framework import generics
from shortner.models import ShortUrl
from shortner.serializers import ShortUrlSerializer
from rest_framework.permissions import IsAuthenticated,AllowAny
# Create your views here.
from django.shortcuts import get_object_or_404,redirect
from django.views import View

class RedirectShortUrlView(View):
    def get(self,request,short_url):
        url = get_object_or_404(
            ShortUrl,
            short_url=short_url
        )
        url.count += 1
        url.save()
        return redirect(url.original_url)



class ShortUrlListCreateAPIView(generics.ListCreateAPIView):
    queryset=ShortUrl.objects.all()
    serializer_class=ShortUrlSerializer
    def get_permissions(self):
        permission_classes=[AllowAny]
        if self.request.method=='POST':
            return [IsAuthenticated()]
        return [AllowAny()]       
    def get_queryset(self):
        queryset=super().get_queryset()
        if not self.request.user.is_staff:
            queryset=queryset.filter(user=self.request.user)
        return queryset 


class ShortUrlRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset=ShortUrl.objects.all()
    serializer_class=ShortUrlSerializer
    permissions_class=[IsAuthenticated]    
    lookup_field = "id"
    lookup_url_kwarg = "id"
    def get_permissions(self):
        return [IsAuthenticated()]       
    def get_queryset(self):
        queryset=super().get_queryset()
        if not self.request.user.is_staff:
            queryset=queryset.filter(user=self.request.user)
        return queryset 
    

