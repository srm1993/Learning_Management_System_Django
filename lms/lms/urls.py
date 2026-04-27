"""
URL configuration for lms project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from my_app import views as my_views

from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',my_views.login),
    path('register/',my_views.register),
    path('adminhome/',my_views.adminHome),
    path('teacherhome/',my_views.teacherHome),
    path('studenthome/',my_views.studentHome),
    path('viewuser/',my_views.viewuser),
    path('changeStatus/<int:id>',my_views.changeStatus),
    path('addBranch/',my_views.addBranch),
    path('addSemester/',my_views.addSemester),
    path('assign_student/',my_views.assign_student),
    path('logout/',my_views.logout),
    path('uploadVideo/',my_views.upload_video),
    path('allVideos/',my_views.all_videos),
    path('deleteVideo/<int:id>',my_views.deleteVideo),
    path('deleteBranch/<int:id>',my_views.deleteBranch),
    path('deleteSemester/<int:id>',my_views.deleteSemester),
    path('viewVideos/', my_views.view_videos),
    path('viewProfile/', my_views.view_profile),
    path('viewAdminProfile/', my_views.view_admin_profile),
    path('viewTeacherProfile/', my_views.view_teacher_profile),
    path('changePassword/', my_views.change_password),
    path('adminChangePassword/', my_views.admin_change_password),
    path('teacherChangePassword/', my_views.teacher_change_password),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


