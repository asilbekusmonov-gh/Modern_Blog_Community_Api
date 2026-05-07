from django.urls import path, include
from drf_spectacular.contrib import rest_auth
from rest_framework.routers import SimpleRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from apps.views import PostViewSet

router = SimpleRouter(trailing_slash=False)
router.register('posts', PostViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('token', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh', TokenRefreshView.as_view(), name='token_refresh'),

]
