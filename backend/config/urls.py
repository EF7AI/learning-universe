from django.contrib import admin
from django.urls import path
from learning import views, access_links
urlpatterns=[path('api/access-links/inspect/',access_links.inspect_link),path('api/access-links/redeem/',access_links.redeem),path('admin/',admin.site.urls),path('api/health/',views.health),path('api/session/',views.session),path('api/register/',views.register),path('api/login/',views.sign_in),path('api/logout/',views.sign_out),path('api/content/',views.content),path('api/content/<slug:slug>/',views.content_detail),path('api/content/<slug:slug>/checkpoint/',views.django_checkpoint),path('api/content/<slug:slug>/teacher-solution/<slug:key>/',views.teacher_solution),path('api/content/<slug:slug>/answer/<slug:key>/',views.check_answer)]
