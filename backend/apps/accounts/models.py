import uuid

from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models
from django.utils import timezone

from apps.common.models import TimeStampedUUIDModel


class UserManager(BaseUserManager):
    def create_user(self, username: str, password: str | None = None, email: str | None = None, **extra_fields):
        if not username:
            raise ValueError("Username is required.")
        username = username.strip()
        normalized_email = self.normalize_email(email).strip().lower() if email else None
        if normalized_email == "":
            normalized_email = None
        user = self.model(username=username, email=normalized_email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, username: str, password: str | None = None, email: str | None = None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)
        user = self.create_user(username=username, password=password, email=email, **extra_fields)
        RoleAssignment.objects.get_or_create(user=user, role=RoleAssignment.Role.ADMIN)
        RoleAssignment.objects.get_or_create(user=user, role=RoleAssignment.Role.LEARNER)
        return user


class User(AbstractBaseUser, PermissionsMixin):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    username = models.CharField(max_length=150, unique=True, db_index=True)
    email = models.EmailField(unique=True, null=True, blank=True, db_index=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(default=timezone.now)

    objects = UserManager()

    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = []

    class Meta:
        ordering = ["-date_joined"]

    def __str__(self) -> str:
        return self.username

    @property
    def role_codes(self) -> list[str]:
        codes = list(self.role_assignments.values_list("role", flat=True))
        if self.is_superuser and RoleAssignment.Role.ADMIN not in codes:
            codes.append(RoleAssignment.Role.ADMIN)
        return sorted(set(codes))


class LearnerProfile(TimeStampedUUIDModel):
    class TargetVariant(models.TextChoices):
        INTERNATIONAL = "international", "International English"
        EN_US = "en-US", "American English (en-US)"
        EN_GB = "en-GB", "British English (en-GB)"

    class OnboardingStatus(models.TextChoices):
        PENDING = "pending", "Pending"
        ZERO_START = "zero_start", "Zero Start"
        PLACEMENT = "placement_completed", "Placement Completed"
        COMPLETED = "completed", "Completed"

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    display_name = models.CharField(max_length=120, blank=True, default="")
    native_language = models.CharField(max_length=16, default="vi")
    target_variant = models.CharField(
        max_length=32, choices=TargetVariant.choices, default=TargetVariant.INTERNATIONAL
    )
    timezone = models.CharField(max_length=64, default="Asia/Ho_Chi_Minh")
    daily_goal_minutes = models.PositiveSmallIntegerField(default=20)
    onboarding_status = models.CharField(
        max_length=32, choices=OnboardingStatus.choices, default=OnboardingStatus.PENDING
    )
    learning_goal = models.CharField(max_length=255, blank=True, default="")

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(daily_goal_minutes__gte=5, daily_goal_minutes__lte=240),
                name="learner_profile_daily_goal_range",
            )
        ]

    def __str__(self) -> str:
        return f"Profile<{self.user.username}>"


class UserPreference(TimeStampedUUIDModel):
    class UILanguage(models.TextChoices):
        VI = "vi", "Tiếng Việt"
        EN = "en", "English"

    class ExplanationLanguage(models.TextChoices):
        BILINGUAL = "bilingual", "Bilingual (VI + EN)"
        VI = "vi", "Vietnamese first"
        EN = "en", "English first"

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="preferences")
    ui_language = models.CharField(max_length=8, choices=UILanguage.choices, default=UILanguage.VI)
    explanation_language = models.CharField(
        max_length=16, choices=ExplanationLanguage.choices, default=ExplanationLanguage.BILINGUAL
    )
    audio_settings = models.JSONField(default=dict, blank=True)
    accessibility_settings = models.JSONField(default=dict, blank=True)

    def __str__(self) -> str:
        return f"Preferences<{self.user.username}>"


class ConsentRecord(models.Model):
    class ConsentType(models.TextChoices):
        AUDIO_RECORDING = "audio_recording", "Audio Recording Storage"
        DATA_PROCESSING = "data_processing", "Learning Data Processing"
        AI_TUTOR = "ai_tutor", "Optional AI Tutor Usage"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="consents")
    consent_type = models.CharField(max_length=64, choices=ConsentType.choices, db_index=True)
    version = models.CharField(max_length=32, default="1.0")
    granted_at = models.DateTimeField(default=timezone.now)
    revoked_at = models.DateTimeField(null=True, blank=True)
    metadata = models.JSONField(default=dict, blank=True)

    class Meta:
        ordering = ["-granted_at"]
        indexes = [models.Index(fields=["user", "consent_type"])]

    @property
    def is_active(self) -> bool:
        return self.revoked_at is None


class RoleAssignment(models.Model):
    class Role(models.TextChoices):
        LEARNER = "LEARNER", "Learner"
        CONTENT_EDITOR = "CONTENT_EDITOR", "Content Editor"
        ADMIN = "ADMIN", "Administrator"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="role_assignments")
    role = models.CharField(max_length=32, choices=Role.choices, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["user", "role"], name="unique_user_role"),
        ]
        ordering = ["role"]

    def __str__(self) -> str:
        return f"{self.user.username}:{self.role}"
