from django import forms

from .models import Post, Profile

ALLOWED_TYPES = ("image/jpeg", "image/png", "image/gif", "image/webp")
MAX_SIZE = 5 * 1024 * 1024  # 5 MB


def _validate_image(image):
    if image and hasattr(image, "content_type"):
        if image.content_type not in ALLOWED_TYPES:
            raise forms.ValidationError("Please upload a JPG, PNG, GIF or WEBP image.")
        if image.size > MAX_SIZE:
            raise forms.ValidationError("Image must be 5 MB or smaller.")
    return image


class ProfilePictureForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["profile_picture"]

    def clean_profile_picture(self):
        return _validate_image(self.cleaned_data.get("profile_picture"))


class CoverPhotoForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["cover_photo"]

    def clean_cover_photo(self):
        return _validate_image(self.cleaned_data.get("cover_photo"))


class ProfileInfoForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["full_name", "bio", "works_at", "studied_at", "lives_in"]


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["content", "image"]
        widgets = {
            "content": forms.Textarea(attrs={"rows": 2, "placeholder": "What's on your mind?"}),
        }

    def clean_image(self):
        return _validate_image(self.cleaned_data.get("image"))
