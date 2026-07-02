from django.urls import path
from . import views

app_name = 'polls'
urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    path('<int:pk>/', views.DetailView.as_view(), name='detail'),
    path('<int:pk>/results/', views.ResultsView.as_view(), name='results'),
    path('<int:question_id>/vote/', views.vote, name='vote'),
    path('old/', views.index, name='old-index'),
    path("old/<int:question_id>/", views.detail, name="old-detail"),
    path("old/<int:question_id>/results/", views.results, name="old-results"),
    path("old/<int:question_id>/vote/", views.vote, name="old-vote")
]
