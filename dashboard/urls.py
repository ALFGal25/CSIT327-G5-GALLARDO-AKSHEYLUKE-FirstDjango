from django.urls import path
from .views import DashboardView, UserListView

urlpatterns = [
    path("", DashboardView.as_view(), name="dashboard"),
    path("manage/users/", UserListView.as_view(), name="user_list"),
]