from rest_framework import serializers
from rest_framework.relations import SlugRelatedField

from invites.models import Invite, Tag, Category, City
from users.models import User


class ShortUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name')


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = '__all__'


class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = '__all__'


class InviteReadSerializer(serializers.ModelSerializer):
    city = SlugRelatedField(slug_field='name', queryset=City.objects.all())
    tags = TagSerializer(many=True)
    category = SlugRelatedField(slug_field='name', queryset=Category.objects.all())
    organizer = ShortUserSerializer()

    class Meta:
        model = Invite
        fields = '__all__'


class InviteModifiedSerializer(serializers.ModelSerializer):

    class Meta:
        model = Invite
        exclude = ('organizer',)

    def to_representation(self, obj):
        return InviteReadSerializer(obj).data
