from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        STUDENT = 'student', 'Ученик'
        SCHOOL_TEACHER = 'school_teacher', 'Учитель (школа)'
        UNIVERSITY_TEACHER = 'university_teacher', 'Преподаватель (университет)'
        PARENT = 'parent', 'Родитель'
        ADMIN = 'admin', 'Администратор'

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.STUDENT,
    )

    SELF_REGISTRATION_ROLES = [
        Role.STUDENT,
        Role.SCHOOL_TEACHER,
        Role.PARENT,
    ]

    @classmethod
    def get_self_registration_roles(cls):
        return cls.SELF_REGISTRATION_ROLES

    def get_display_role(self):
        """Для суперпользователя всегда показываем Администратор."""
        if self.is_superuser:
            return self.Role.ADMIN.label
        return self.get_role_display()
