import pytest
from django.urls import reverse

from apps.accounts.models import ConsentRecord, User


@pytest.mark.django_db
def test_health_endpoint(api_client):
    res = api_client.get(reverse("health-check"))
    assert res.status_code == 200
    assert res.json()["status"] == "ok"
    assert res.json()["database"] == "connected"
    assert res.json()["ai_configured"] is False
    assert "X-Request-ID" in res


@pytest.mark.django_db
def test_register_login_me_logout_flow(api_client):
    reg = api_client.post(
        reverse("auth-register"),
        {
            "username": "minh_anh",
            "password": "SafePassword2026!",
            "display_name": "Minh Anh",
        },
        format="json",
    )
    assert reg.status_code == 201
    body = reg.json()
    assert body["user"]["username"] == "minh_anh"
    assert body["user"]["roles"] == ["LEARNER"]
    assert body["profile"]["display_name"] == "Minh Anh"
    assert body["profile"]["daily_goal_minutes"] == 20

    me = api_client.get(reverse("auth-me"))
    assert me.status_code == 200
    assert me.json()["user"]["username"] == "minh_anh"

    logout_res = api_client.post(reverse("auth-logout"))
    assert logout_res.status_code == 200

    me_after = api_client.get(reverse("auth-me"))
    assert me_after.status_code == 403
    assert me_after.json()["error"]["code"] == "NOT_AUTHENTICATED"
    assert "request_id" in me_after.json()["error"]

    login_res = api_client.post(
        reverse("auth-login"),
        {"username": "minh_anh", "password": "SafePassword2026!"},
        format="json",
    )
    assert login_res.status_code == 200
    assert login_res.json()["user"]["username"] == "minh_anh"


@pytest.mark.django_db
def test_csrf_enforced_for_authenticated_unsafe_method(csrf_api_client, create_user):
    user = create_user(username="csrf_user", password="StrongPassword123!")
    csrf_res = csrf_api_client.get(reverse("auth-csrf"))
    assert csrf_res.status_code == 200
    token = csrf_res.json()["csrfToken"]

    login_res = csrf_api_client.post(
        reverse("auth-login"),
        {"username": user.username, "password": "StrongPassword123!"},
        format="json",
        HTTP_X_CSRFTOKEN=token,
    )
    assert login_res.status_code == 200

    # Without CSRF token -> 403
    bad_patch = csrf_api_client.patch(
        reverse("profile"),
        {"daily_goal_minutes": 30},
        format="json",
    )
    assert bad_patch.status_code == 403

    # Refresh token from cookie after login
    new_token = csrf_api_client.cookies["csrftoken"].value
    good_patch = csrf_api_client.patch(
        reverse("profile"),
        {"daily_goal_minutes": 30, "onboarding_status": "zero_start"},
        format="json",
        HTTP_X_CSRFTOKEN=new_token,
    )
    assert good_patch.status_code == 200
    assert good_patch.json()["daily_goal_minutes"] == 30
    assert good_patch.json()["onboarding_status"] == "zero_start"


@pytest.mark.django_db
def test_profile_preferences_validation_and_isolation(api_client, create_user):
    user_a = create_user(username="user_a", password="StrongPassword123!")
    user_b = create_user(username="user_b", password="StrongPassword123!")

    api_client.force_authenticate(user=user_a)
    bad_goal = api_client.patch(reverse("profile"), {"daily_goal_minutes": 1}, format="json")
    assert bad_goal.status_code == 400
    assert bad_goal.json()["error"]["code"] == "VALIDATION_ERROR"
    assert "daily_goal_minutes" in bad_goal.json()["error"]["fields"]

    pref_res = api_client.patch(
        reverse("preferences"),
        {"ui_language": "en", "explanation_language": "bilingual"},
        format="json",
    )
    assert pref_res.status_code == 200
    assert pref_res.json()["ui_language"] == "en"

    # Switch to user B: preferences must be isolated
    api_client.force_authenticate(user=user_b)
    b_pref = api_client.get(reverse("preferences"))
    assert b_pref.status_code == 200
    assert b_pref.json()["ui_language"] == "vi"


@pytest.mark.django_db
def test_consents_export_and_delete_account(api_client, create_user):
    user = create_user(username="privacy_user", password="StrongPassword123!")
    api_client.force_authenticate(user=user)

    grant = api_client.post(
        reverse("privacy-consents"),
        {"consent_type": "audio_recording", "version": "1.0", "granted": True},
        format="json",
    )
    assert grant.status_code == 201
    assert grant.json()["is_active"] is True

    revoke = api_client.post(
        reverse("privacy-consents"),
        {"consent_type": "audio_recording", "version": "1.0", "granted": False},
        format="json",
    )
    assert revoke.status_code == 201
    assert revoke.json()["is_active"] is False
    assert ConsentRecord.objects.filter(user=user, revoked_at__isnull=True).count() == 0

    export_res = api_client.get(reverse("privacy-export"))
    assert export_res.status_code == 200
    assert export_res.json()["user"]["username"] == "privacy_user"
    assert len(export_res.json()["consents"]) == 1

    wrong_del = api_client.post(
        reverse("privacy-delete-account"),
        {"password": "WrongPassword!", "confirm_username": "privacy_user"},
        format="json",
    )
    assert wrong_del.status_code == 400

    ok_del = api_client.post(
        reverse("privacy-delete-account"),
        {"password": "StrongPassword123!", "confirm_username": "privacy_user"},
        format="json",
    )
    assert ok_del.status_code == 200
    assert not User.objects.filter(username="privacy_user").exists()
