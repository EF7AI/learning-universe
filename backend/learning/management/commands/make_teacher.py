"""Give a user the teacher role: staff + group «Учителя» (solutions and homework export).

Usage: manage.py make_teacher <username>        (add)
       manage.py make_teacher <username> --remove
The user also needs approved access (normal for every student/teacher account).
"""
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.management.base import BaseCommand, CommandError

from learning.models import AccessRequest
from learning.teacher_access import may_read_teacher_solutions


class Command(BaseCommand):
    help = 'Make a user a teacher (or remove the role with --remove).'

    def add_arguments(self, parser):
        parser.add_argument('username')
        parser.add_argument('--remove', action='store_true')

    def handle(self, *args, username, remove, **options):
        user = get_user_model().objects.filter(username=username).first()
        if user is None:
            raise CommandError(f'No user «{username}».')
        group = Group.objects.get(name='Учителя')
        if remove:
            user.groups.remove(group)
            if not user.is_superuser:
                user.is_staff = False
                user.save(update_fields=['is_staff'])
        else:
            user.groups.add(group)
            user.is_staff = True
            user.save(update_fields=['is_staff'])
        approved = AccessRequest.objects.filter(user=user, status='approved').exists()
        self.stdout.write(self.style.SUCCESS(
            f'{username}: teacher={may_read_teacher_solutions(user)} (access approved: {approved}).'))
