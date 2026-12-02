from django.urls import include, path
from rest_framework.routers import DefaultRouter

from api.views import (
    CategoryViewSet, CommentViewSet, GenreViewSet,
    ReviewViewSet, SignupViewSet, TitleViewSet, UserViewSet,
)

router = DefaultRouter()
router.register('users', UserViewSet, basename='users')
router.register('categories', CategoryViewSet, basename='categories')
router.register('genres', GenreViewSet, basename='genres')
router.register('titles', TitleViewSet, basename='titles')
router.register('auth', SignupViewSet, basename='auth')

reviews_router = DefaultRouter()
reviews_router.register(
    r'titles/(?P<title_id>\d+)/reviews',
    ReviewViewSet, basename='reviews',
)
reviews_router.register(
    r'titles/(?P<title_id>\d+)/reviews/(?P<review_id>\d+)/comments',
    CommentViewSet, basename='comments',
)

v1_patterns = [
    path('', include(router.urls)),
    path('', include(reviews_router.urls)),
]

urlpatterns = [path('v1/', include(v1_patterns))]
