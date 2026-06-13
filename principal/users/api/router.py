from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import UserApiViewset, UserView


router_user = DefaultRouter()
router_user.register(prefix='users', 
                     viewset=UserApiViewset, 
                     basename='users')

urlpatterns = [
   path('mi/perfil', UserView.as_view())
]
