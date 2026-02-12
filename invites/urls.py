from django.urls import path

from invites.views import (
    IndexView,
    InviteDetailView,
    InvitesByTagView,
    InviteCreateView,
)


app_name = 'invites'

urlpatterns = [
    path('invite/create/', InviteCreateView.as_view(), name='invite_create'),
    path('invite/<int:invite_id>/', InviteDetailView.as_view(), name='invite_detail'),
    path('tag/<slug:tag_slug>/', InvitesByTagView.as_view(), name='tag_detail'),
    path('', IndexView.as_view(), name='index'),
]