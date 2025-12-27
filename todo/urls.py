from django.urls import path
from . import views

urlpatterns = [
    
    #add task
    path('addTask/', views.addTask , name='addTask' ),
    #done
    path('mark_as_done/<int:id>/', views.mark_as_done , name='mark_as_done' ),
    #undone
    path('mark_as_undone/<int:id>/', views.mark_as_undone , name='mark_as_undone' ),
    #edit
    path('editTask/<int:id>/', views.editTask , name='editTask' ),
    #delete
    path('deleteTask/<int:id>/', views.deleteTask , name='deleteTask' ),
]
