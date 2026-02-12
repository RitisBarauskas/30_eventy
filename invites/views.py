from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse
from django.views.generic import DetailView, ListView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin

from invites.constants import INVITES_PER_PAGE
from invites.models import Invite, Tag
from invites.forms import InviteForm


class IndexView(ListView):
    template_name = 'invites/index.html'
    context_object_name = 'invites'
    queryset = Invite.objects.prefetch_related(
        'tags',
    ).select_related(
        'city',
        'category',
    ).all()[:INVITES_PER_PAGE]


class InviteDetailView(DetailView):
    model = Invite
    template_name = 'invites/invite_detail.html'
    context_object_name = 'invite'
    pk_url_kwarg = 'invite_id'


class InvitesByTagView(ListView):
    template_name = 'invites/tag_detail.html'
    context_object_name = 'invites'

    def get_queryset(self):
        tag_slug = self.kwargs.get('tag_slug')
        tag = get_object_or_404(Tag, slug=tag_slug)
        return tag.invites.prefetch_related(
            'tags',
        ).select_related(
            'city',
            'category',
        ).all()


class InviteCreateView(LoginRequiredMixin, CreateView):
    template_name = 'invites/invite_form.html'
    form_class = InviteForm

    def get_success_url(self):
        return reverse('invites:index')

    def form_valid(self, form):
        obj = super().form_valid(form)
        self.object.organizer = self.request.user
        self.object.save()
        return obj
