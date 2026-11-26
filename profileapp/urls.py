from django.urls import path

from . import views

urlpatterns = [
    path("", views.profile_view, name="profile"),
    path("upload-picture/", views.upload_picture, name="upload_picture"),
    path("upload-cover/", views.upload_cover, name="upload_cover"),
    path("edit/", views.edit_profile, name="edit_profile"),
    path("post/new/", views.create_post, name="create_post"),
    path("post/<int:pk>/delete/", views.delete_post, name="delete_post"),
]
