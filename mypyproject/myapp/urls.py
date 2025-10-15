from django.urls import path
from myapp import views

urlpatterns = [
    path('home', views.project_home, name='home'),
   
     path('post',views.project_newpost,name="post"),
     
    path('adddetailsaction',views.project_show,name='project_show'),
    path('home', views.project_home, name='home'),
    path('displayblog',views.displayblog,name="displayblog"),
    path('<int:pk>/',views.getblog,name='getblog'),  
    path('delete/<int:pk>/', views.blogdelete, name="blogdelete"),

]
