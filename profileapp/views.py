from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import CoverPhotoForm, PostForm, ProfileInfoForm, ProfilePictureForm
from .models import Post, Profile


def get_profile():
    profile = Profile.objects.first()
    if profile is None:
        profile = Profile.objects.create()
    return profile


def profile_view(request):
    profile = get_profile()
    context = {
        "profile": profile,
        "posts": profile.posts.all(),
        "post_form": PostForm(),
        "picture_form": ProfilePictureForm(),
        "cover_form": CoverPhotoForm(),
    }
    return render(request, "profileapp/profile.html", context)


@require_POST
def upload_picture(request):
    profile = get_profile()
    form = ProfilePictureForm(request.POST, request.FILES, instance=profile)
    if form.is_valid() and request.FILES.get("profile_picture"):
        form.save()
        messages.success(request, "Profile picture updated!")
    else:
        error = form.errors.get("profile_picture")
        messages.error(request, error[0] if error else "Please choose an image to upload.")
    return redirect("profile")


@require_POST
def upload_cover(request):
    profile = get_profile()
    form = CoverPhotoForm(request.POST, request.FILES, instance=profile)
    if form.is_valid() and request.FILES.get("cover_photo"):
        form.save()
        messages.success(request, "Cover photo updated!")
    else:
        error = form.errors.get("cover_photo")
        messages.error(request, error[0] if error else "Please choose an image to upload.")
    return redirect("profile")


def edit_profile(request):
    profile = get_profile()
    if request.method == "POST":
        form = ProfileInfoForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile details saved.")
            return redirect("profile")
    else:
        form = ProfileInfoForm(instance=profile)
    return render(request, "profileapp/edit_profile.html", {"profile": profile, "form": form})


@require_POST
def create_post(request):
    profile = get_profile()
    form = PostForm(request.POST, request.FILES)
    if form.is_valid():
        post = form.save(commit=False)
        post.profile = profile
        post.save()
        messages.success(request, "Posted!")
    else:
        messages.error(request, "Could not create the post. Check your text and image.")
    return redirect("profile")


@require_POST
def delete_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    post.delete()
    messages.success(request, "Post deleted.")
    return redirect("profile")
