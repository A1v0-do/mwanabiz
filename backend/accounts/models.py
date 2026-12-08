from django.conf import settings
from django.db import models


class Profile(models.Model):
    OWNER = 'owner'
    STAFF = 'staff'
    ROLE_CHOICES = [
        (OWNER, 'Owner'),
        (STAFF, 'Staff'),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profile',
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default=OWNER)
    business = models.ForeignKey(
        'ledger.Business',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='members',
    )
    outlet = models.ForeignKey(
        'ledger.Outlet',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='staff_members',
    )

    def __str__(self):
        return f'{self.user.username} ({self.role})'