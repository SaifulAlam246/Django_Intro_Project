from django.urls import path
from tasks.views import manager_dashboard,user_dashboard,form_veiw
urlpatterns = [
   path("manager-dashboard/",manager_dashboard),
   path("user-dashboard/",user_dashboard),
   path("form-view/",form_veiw)
]