from django.db import models


class Profile(models.Model):
    full_name = models.CharField(max_length=100, default="Juan Dela Cruz")
    bio = models.CharField(max_length=160, blank=True, default="Living life one day at a time.")
    works_at = models.CharField(max_length=100, blank=True, default="Student")
    studied_at = models.CharField(max_length=100, blank=True)
    lives_in = models.CharField(max_length=100, blank=True, default="Laguna, Philippines")
    profile_picture = models.ImageField(upload_to="profile_pics/", blank=True, null=True)
    cover_photo = models.ImageField(upload_to="cover_photos/", blank=True, null=True)
    friends_count = models.PositiveIntegerField(default=120)

    def __str__(self):
        return self.full_name


class Post(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="posts")
    content = models.TextField(max_length=1000)
    image = models.ImageField(upload_to="post_images/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.content[:40]
