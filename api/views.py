from rest_framework import viewsets

from api.serializers import (
    CitySerializer,
    CategorySerializer,
    TagSerializer,
    InviteReadSerializer,
    InviteModifiedSerializer,
)
from invites.models import Invite, City, Category, Tag


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class CityViewSet(viewsets.ModelViewSet):
    queryset = City.objects.all()
    serializer_class = CitySerializer


class TagViewSet(viewsets.ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer


class InviteViewSet(viewsets.ModelViewSet):
    queryset = Invite.objects.all()

    def perform_create(self, serializer):
        serializer.save(organizer=self.request.user)

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return InviteReadSerializer

        return InviteModifiedSerializer

