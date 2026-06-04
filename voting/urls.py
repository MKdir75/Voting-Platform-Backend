from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CandidateViewSet, VoteViewSet, signup, login

router = DefaultRouter()
router.register(r'candidates', CandidateViewSet)
router.register(r'votes', VoteViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('signup/', signup),
    path('login/', login),
]
