from django.contrib.auth import authenticate
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers

from apps.accounts.models import ConsentRecord, LearnerProfile, RoleAssignment, User, UserPreference


class UserSerializer(serializers.ModelSerializer):
    roles = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ["id", "username", "email", "is_active", "is_superuser", "date_joined", "roles"]
        read_only_fields = fields

    def get_roles(self, obj: User) -> list[str]:
        return obj.role_codes


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField(min_length=3, max_length=150)
    email = serializers.EmailField(required=False, allow_blank=True, allow_null=True)
    password = serializers.CharField(write_only=True, min_length=8)
    display_name = serializers.CharField(max_length=120, required=False, allow_blank=True)

    def validate_username(self, value: str) -> str:
        cleaned = value.strip()
        if User.objects.filter(username__iexact=cleaned).exists():
            raise serializers.ValidationError("This username is already taken.")
        return cleaned

    def validate_email(self, value: str | None) -> str | None:
        if not value:
            return None
        cleaned = value.strip().lower()
        if User.objects.filter(email__iexact=cleaned).exists():
            raise serializers.ValidationError("This email is already registered.")
        return cleaned

    def validate_password(self, value: str) -> str:
        try:
            validate_password(value)
        except DjangoValidationError as exc:
            raise serializers.ValidationError(list(exc.messages))
        return value

    def create(self, validated_data):
        display_name = validated_data.pop("display_name", "")
        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data.get("email"),
            password=validated_data["password"],
        )
        LearnerProfile.objects.create(
            user=user,
            display_name=display_name or user.username,
        )
        UserPreference.objects.create(
            user=user,
            audio_settings={"playback_rate": 1.0, "auto_play_audio": False},
            accessibility_settings={"reduced_motion": False, "font_scale": "normal"},
        )
        RoleAssignment.objects.create(user=user, role=RoleAssignment.Role.LEARNER)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        user = authenticate(
            request=self.context.get("request"),
            username=attrs["username"].strip(),
            password=attrs["password"],
        )
        if not user:
            raise serializers.ValidationError({"non_field_errors": ["Invalid username or password."]})
        if not user.is_active:
            raise serializers.ValidationError({"non_field_errors": ["This account is inactive."]})
        attrs["user"] = user
        return attrs


class LearnerProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = LearnerProfile
        fields = [
            "id",
            "display_name",
            "native_language",
            "target_variant",
            "timezone",
            "daily_goal_minutes",
            "onboarding_status",
            "learning_goal",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]

    def validate_daily_goal_minutes(self, value: int) -> int:
        if value < 5 or value > 240:
            raise serializers.ValidationError("Daily goal must be between 5 and 240 minutes.")
        return value


class UserPreferenceSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserPreference
        fields = [
            "id",
            "ui_language",
            "explanation_language",
            "audio_settings",
            "accessibility_settings",
            "updated_at",
        ]
        read_only_fields = ["id", "updated_at"]


class ConsentRecordSerializer(serializers.ModelSerializer):
    is_active = serializers.BooleanField(read_only=True)

    class Meta:
        model = ConsentRecord
        fields = [
            "id",
            "consent_type",
            "version",
            "granted_at",
            "revoked_at",
            "is_active",
            "metadata",
        ]
        read_only_fields = ["id", "granted_at", "is_active"]


class ConsentMutationSerializer(serializers.Serializer):
    consent_type = serializers.ChoiceField(choices=ConsentRecord.ConsentType.choices)
    version = serializers.CharField(max_length=32, default="1.0")
    granted = serializers.BooleanField(default=True)
    metadata = serializers.JSONField(required=False, default=dict)


class DeleteAccountSerializer(serializers.Serializer):
    password = serializers.CharField(write_only=True)
    confirm_username = serializers.CharField()
