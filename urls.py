"""
URL configuration for faceattendance project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from face import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('add-student/', views.add_student, name='add_student'),
    path('success/', views.success_page, name='success_page'),
    path('search/', views.search_student, name='search_student'),
    path('student/<int:pk>/', views.student_detail, name='student_detail'),
    path('student/<int:pk>/edit/', views.edit_student, name='edit_student'),
    path('images-details/', views.images_details, name='images_details'),
    path('delete-image/<int:image_id>/', views.delete_image, name='delete_image'),
    path('contact/', views.contact, name='contact'),
    path('help/', views.help, name='help'),
    path('attendance-list/', views.attendance_list, name='attendance_list'),
    path('download-attendance-pdf/', views.download_attendance_pdf, name='download_attendance_pdf'),
    path('mark-attendance/', views.mark_attendance, name='mark_attendance'),
    path('edit-attendance/<int:attendance_id>/', views.edit_attendance, name='edit_attendance'),
    path('login/', views.login_system, name='login_system'),
    path('forgot-password/', views.forgot_password, name='forgot_password'),
    path('reset-password/<str:signed_id>/', views.reset_password, name='reset_password'),
    path('login_student/', views.login_student, name='login_student'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('student-profile/<int:student_id>/', views.student_profile, name='student_profile'),
    path('mission_vision/', views.mission_vision, name='mission_vision'),
    path('management/', views.management, name='management'),
    path('about/', views.about, name='about'),
    path('table/', views.table, name='table'),
    path('inform/', views.inform, name='inform'),
    path('logout/', views.logout, name='logout'),
    path('student_help/', views.student_help, name='student_help'),
    path('admin_logout/', views.admin_logout, name='admin_logout'),
    path('check_attendance/',views.check_attendance, name='check_attendance'),   
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
