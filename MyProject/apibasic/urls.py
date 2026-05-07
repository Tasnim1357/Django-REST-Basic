from django.urls import include, path
from .views import ArticleAPIView, ArticleDetailAPIView, ArticleViewSet, GenericAPIView, article_detail, article_list
from rest_framework.routers import DefaultRouter

APP_NAME = 'apibasic'

router= DefaultRouter()
router.register('article', ArticleViewSet, basename='article')
urlpatterns = [
    # path('article/', article_list, name='article_list'),
    # path('article/', article_list),
    # path('article/', ArticleAPIView.as_view()),
    # path('article/<int:pk>/', article_detail),
    # path('article/<int:id>/', ArticleDetailAPIView.as_view()),
    # path('article/', GenericAPIView.as_view()),
    path('generic/article/', GenericAPIView.as_view()),
    path('generic/article/<int:id>/', GenericAPIView.as_view()),
    path('viewset/', include(router.urls)),
]