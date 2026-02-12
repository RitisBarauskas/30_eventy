from django import forms

from invites.models import Invite


class InviteForm(forms.ModelForm):
    class Meta:
        model = Invite
        fields = (
            'title',
            'description',
            'category',
            'tags',
            'city',
            'date_event',
            'capacity',
            'place',
        )
        widgets = {
            'date_event': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }
