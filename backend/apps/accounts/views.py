from django.contrib.auth import login, logout
from django.middleware.csrf import get_token
from django.utils import timezone
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView

from apps.accounts.models import ConsentRecord, LearnerProfile, RoleAssignment, UserPreference
from apps.accounts.serializers import (
    ConsentMutationSerializer,
    ConsentRecordSerializer,
    DeleteAccountSerializer,
    LearnerProfileSerializer,
    LoginSerializer,
    RegisterSerializer,
    UserPreferenceSerializer,
    UserSerializer,
)
from apps.common.audit import log_audit_event
from apps.common.exceptions import error_response


def _ensure_user_records(user):
    profile, _ = LearnerProfile.objects.get_or_create(
        user=user, defaults={"display_name": user.username}
    )
    preferences, _ = UserPreference.objects.get_or_create(
        user=user,
        defaults={
            "audio_settings": {"playback_rate": 1.0, "auto_play_audio": False},
            "accessibility_settings": {"reduced_motion": False, "font_scale": "normal"},
        },
    )
    RoleAssignment.objects.get_or_create(user=user, role=RoleAssignment.Role.LEARNER)
    return profile, preferences


class CSRFTokenView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        token = get_token(request)
        return Response({"csrfToken": token})


class RegisterView(APIView):
    permission_classes = [AllowAny]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "auth"

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        login(request, user)
        profile, preferences = _ensure_user_records(user)
        log_audit_event(
            actor=user,
            action="user.registered",
            object_type="User",
            object_id=str(user.id),
        )
        return Response(
            {
                "user": UserSerializer(user).data,
                "profile": LearnerProfileSerializer(profile).data,
                "preferences": UserPreferenceSerializer(preferences).data,
            },
            status=status.HTTP_201_CREATED,
        )


class LoginView(APIView):
    permission_classes = [AllowAny]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "auth"

    def post(self, request):
        serializer = LoginSerializer(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data["user"]
        login(request, user)
        profile, preferences = _ensure_user_records(user)
        log_audit_event(
            actor=user,
            action="user.logged_in",
            object_type="User",
            object_id=str(user.id),
        )
        return Response(
            {
                "user": UserSerializer(user).data,
                "profile": LearnerProfileSerializer(profile).data,
                "preferences": UserPreferenceSerializer(preferences).data,
            }
        )


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user
        log_audit_event(
            actor=user,
            action="user.logged_out",
            object_type="User",
            object_id=str(user.id),
        )
        logout(request)
        return Response({"detail": "Logged out successfully."})


class MeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        profile, preferences = _ensure_user_records(request.user)
        return Response(
            {
                "user": UserSerializer(request.user).data,
                "profile": LearnerProfileSerializer(profile).data,
                "preferences": UserPreferenceSerializer(preferences).data,
            }
        )


class ProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        profile, _ = _ensure_user_records(request.user)
        return Response(LearnerProfileSerializer(profile).data)

    def patch(self, request):
        profile, _ = _ensure_user_records(request.user)
        serializer = LearnerProfileSerializer(profile, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)


class PreferencesView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        _, preferences = _ensure_user_records(request.user)
        return Response(UserPreferenceSerializer(preferences).data)

    def patch(self, request):
        _, preferences = _ensure_user_records(request.user)
        serializer = UserPreferenceSerializer(preferences, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)


class ConsentListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        consents = ConsentRecord.objects.filter(user=request.user)
        return Response({"results": ConsentRecordSerializer(consents, many=True).data})

    def post(self, request):
        serializer = ConsentMutationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        consent_type = serializer.validated_data["consent_type"]
        version = serializer.validated_data["version"]
        granted = serializer.validated_data["granted"]
        metadata = serializer.validated_data.get("metadata", {})

        now = timezone.now()
        if granted:
            ConsentRecord.objects.filter(
                user=request.user, consent_type=consent_type, revoked_at__isnull=True
            ).update(revoked_at=now)
            record = ConsentRecord.objects.create(
                user=request.user,
                consent_type=consent_type,
                version=version,
                granted_at=now,
                metadata=metadata,
            )
            action = "consent.granted"
        else:
            active = ConsentRecord.objects.filter(
                user=request.user, consent_type=consent_type, revoked_at__isnull=True
            ).first()
            if active:
                active.revoked_at = now
                active.save(update_fields=["revoked_at"])
                record = active
            else:
                record = ConsentRecord.objects.create(
                    user=request.user,
                    consent_type=consent_type,
                    version=version,
                    granted_at=now,
                    revoked_at=now,
                    metadata=metadata,
                )
            action = "consent.revoked"

        log_audit_event(
            actor=request.user,
            action=action,
            object_type="ConsentRecord",
            object_id=str(record.id),
            metadata={"consent_type": consent_type, "version": version},
        )
        return Response(ConsentRecordSerializer(record).data, status=status.HTTP_201_CREATED)


class PrivacyExportView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        profile, preferences = _ensure_user_records(user)
        consents = ConsentRecord.objects.filter(user=user)
        payload = {
            "exported_at": timezone.now().isoformat(),
            "user": UserSerializer(user).data,
            "profile": LearnerProfileSerializer(profile).data,
            "preferences": UserPreferenceSerializer(preferences).data,
            "consents": ConsentRecordSerializer(consents, many=True).data,
            "learning": {},
        }
        # Dynamically include learner domain records when those apps have data
        if hasattr(user, "lesson_progress"):
            payload["learning"]["lesson_progress_count"] = user.lesson_progress.count()
        if hasattr(user, "exercise_attempts"):
            payload["learning"]["exercise_attempts_count"] = user.exercise_attempts.count()
        if hasattr(user, "lexical_states"):
            payload["learning"]["vocabulary_states_count"] = user.lexical_states.count()
        if hasattr(user, "review_items"):
            payload["learning"]["review_items_count"] = user.review_items.count()

        log_audit_event(
            actor=user,
            action="privacy.exported",
            object_type="User",
            object_id=str(user.id),
        )
        return Response(payload)


class DeleteAccountView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = DeleteAccountSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = request.user
        if serializer.validated_data["confirm_username"] != user.username:
            return error_response(
                code="CONFIRMATION_MISMATCH",
                message="Confirmation username does not match.",
                fields={"confirm_username": ["Must exactly match your username."]},
                request=request,
            )
        if not user.check_password(serializer.validated_data["password"]):
            return error_response(
                code="INVALID_PASSWORD",
                message="Password is incorrect.",
                fields={"password": ["Incorrect password."]},
                request=request,
            )

        # Clean up learner uploaded speaking recordings if present
        if hasattr(user, "speaking_submissions"):
            for sub in user.speaking_submissions.select_related("media_asset").all():
                if sub.media_asset:
                    sub.media_asset.delete_file_safely()

        user_id = str(user.id)
        log_audit_event(
            actor=None,
            action="account.deleted",
            object_type="User",
            object_id=user_id,
        )
        logout(request)
        user.delete()
        return Response({"detail": "Account and personal data deleted."}, status=status.HTTP_200_OK)
