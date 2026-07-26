from django.urls import path
from shortner.views import ShortUrlListCreateAPIView,ShortUrlRetrieveUpdateDestroyAPIView,RedirectShortUrlView
urlpatterns = [
    path('short-url/',ShortUrlListCreateAPIView.as_view()),
    path('short-url/<int:id>/',ShortUrlRetrieveUpdateDestroyAPIView.as_view()),
    path('<str:short_url>/',RedirectShortUrlView.as_view()),
] 