from rest_framework import routers
from .views import BookViewSet
#Urls here Jarvis Xavier
router = routers.DefaultRouter()
router.register(r'books', BookViewSet)
urlpatterns = router.urls
