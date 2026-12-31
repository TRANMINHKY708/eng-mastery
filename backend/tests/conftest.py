import pytest
from rest_framework.test import APIClient

from apps.accounts.models import LearnerProfile, RoleAssignment, User, UserPreference


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def csrf_api_client():
    return APIClient(enforce_csrf_checks=True)


@pytest.fixture
def create_user(db):
    def _create_user(
        username="learner1",
        password="StrongPassword123!",
        email=None,
        roles=("LEARNER",),
        is_superuser=False,
    ):
        user = User.objects.create_user(
            username=username,
            password=password,
            email=email,
            is_superuser=is_superuser,
            is_staff=is_superuser,
        )
        LearnerProfile.objects.get_or_create(user=user, defaults={"display_name": username})
        UserPreference.objects.get_or_create(user=user)
        for role in roles:
            RoleAssignment.objects.get_or_create(user=user, role=role)
        return user

    return _create_user
