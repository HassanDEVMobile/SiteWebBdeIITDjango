from django.urls import path
from trajets.views import views

app_name = 'trajets'
urlpatterns = [
   path('',views.index,name='index'),
   path('trajet/<int:pk>/',views.trajet,name="trajet"),
   path('trajet/nouveau/',views.nouveau,name="nouveau"),
   path('trajet/<int:pk>/modifier/',views.modifier,name="modifier"),
   path('statistiques/',views.statistiques,name="statistiques"),
]
