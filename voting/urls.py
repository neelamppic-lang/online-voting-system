from django.urls import path, include
from . import views
from rest_framework import routers
from rest_framework.routers import DefaultRouter
from voting.api import ElectionViewSet, CandidateViewSet, VoteViewSet

router = routers.DefaultRouter()
router.register(r'elections', ElectionViewSet)
router.register(r'candidates', CandidateViewSet)
router.register(r'votes', VoteViewSet)




urlpatterns = [
    path('elections/', views.election_list, name='election_list'),
    path('elections/<int:pk>/', views.election_detail, name='election_detail'),
    path('elections/<int:pk>/vote/', views.cast_vote, name='cast_vote'),
    path('elections/<int:pk>/results/', views.election_results, name='election_results'),
    path('', include(router.urls)),
    path('', views.base_view, name='base'),

]
