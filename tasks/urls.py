from django.urls import path
from tasks.views import manager_dashboard,user_dashboard,form_veiw,update_task,delete_task
urlpatterns = [
   path("manager-dashboard/",manager_dashboard,name="manager-dashboard"),
   path("user-dashboard/",user_dashboard),
   path("form-view/",form_veiw,name="form-view"),
   path("update-task/<int:id>/",update_task,name='update-task'),
   path("delete-task/<int:id>/",delete_task,name='delete-task')
]