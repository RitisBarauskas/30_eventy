from django.http import Http404
from django.shortcuts import render, HttpResponse

from invites.constants import DB, INVITES_PER_PAGE


def index(request):
    invites = DB['invites'][:INVITES_PER_PAGE]

    return render(request, 'invites/index.html', context={'invites': invites})


def invite_detail(request, invite_id):
    invite_detail = None
    for invite in DB['invites']:
        if invite['id'] == invite_id:
            invite_detail = invite
            break

    if not invite_detail:
        return Http404("Invite not found")

    return render(request, 'invites/invite_detail.html', context={'invite': invite_detail})
