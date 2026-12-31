from django.urls import path

from apps.accounts.views import (
    ConsentListCreateView,
    CSRFTokenView,
    DeleteAccountView,
    LoginView,
    LogoutView,
    MeView,
    PreferencesView,
    PrivacyExportView,
    ProfileView,
    RegisterView,
)

urlpatterns = [
    path("auth/csrf/", CSRFTokenView.as_view(), name="auth-csrf"),
    path("auth/register/", RegisterView.as_view(), name="auth-register"),
    path("auth/login/", LoginView.as_view(), name="auth-login"),
    path("auth/logout/", LogoutView.as_view(), name="auth-logout"),
    path("auth/me/", MeView.as_view(), name="auth-me"),
    path("profile/", ProfileView.as_view(), name="profile"),
    path("preferences/", PreferencesView.as_view(), name="preferences"),
    path("privacy/consents/", ConsentListCreateView.as_view(), name="privacy-consents"),
    path("privacy/export/", PrivacyExportView.as_view(), name="privacy-export"),
    path("privacy/delete-account/", DeleteAccountView.as_view(), name="privacy-delete-account"),
]
