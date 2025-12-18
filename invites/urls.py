from django.urls import path

from invites.views import index, invite_detail


app_name = 'invites'

urlpatterns = [
    path('invite/<int:invite_id>/', invite_detail, name='invite_detail'),
    path('', index, name='index'),
]