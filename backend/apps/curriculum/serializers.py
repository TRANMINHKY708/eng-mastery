from rest_framework import serializers

from apps.curriculum.models import (
    CEFRBand,
    Competency,
    Domain,
    LearningObjective,
    Lesson,
    LessonBlock,
    LessonVersion,
    Module,
    ModuleTopic,
    Prerequisite,
    Topic,
    TopicDomainMapping,
    TopicLevelMapping,
)
from apps.curriculum.services import validate_block_content


class CEFRBandSerializer(serializers.ModelSerializer):
    class Meta:
        model = CEFRBand
        fields = ["id", "code", "name", "sequence", "descriptor_summary"]


class DomainSerializer(serializers.ModelSerializer):
    class Meta:
        model = Domain
        fields = ["id", "code", "name", "description", "sequence"]


class CompetencySerializer(serializers.ModelSerializer):
    domain_code = serializers.CharField(source="domain.code", read_only=True)
    level_code = serializers.CharField(source="level.code", read_only=True, allow_null=True)

    class Meta:
        model = Competency
        fields = ["id", "code", "domain", "domain_code", "level", "level_code", "title", "description"]


class LearningObjectiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = LearningObjective
        fields = ["id", "code", "topic", "statement", "observable_evidence", "sequence"]


class TopicLevelMappingSerializer(serializers.ModelSerializer):
    band_code = serializers.CharField(source="band.code", read_only=True)

    class Meta:
        model = TopicLevelMapping
        fields = ["id", "band", "band_code", "rationale", "is_primary"]


class TopicDomainMappingSerializer(serializers.ModelSerializer):
    domain_code = serializers.CharField(source="domain.code", read_only=True)

    class Meta:
        model = TopicDomainMapping
        fields = ["id", "domain", "domain_code"]


class PrerequisiteSerializer(serializers.ModelSerializer):
    source_code = serializers.CharField(source="source_topic.code", read_only=True)
    target_code = serializers.CharField(source="target_topic.code", read_only=True)

    class Meta:
        model = Prerequisite
        fields = ["id", "source_topic", "source_code", "target_topic", "target_code", "rationale"]


class TopicListSerializer(serializers.ModelSerializer):
    primary_domain_code = serializers.CharField(source="primary_domain.code", read_only=True)
    primary_domain_name = serializers.CharField(source="primary_domain.name", read_only=True)
    primary_band_code = serializers.SerializerMethodField()
    objectives_count = serializers.SerializerMethodField()
    published_lessons_count = serializers.SerializerMethodField()

    class Meta:
        model = Topic
        fields = [
            "id",
            "code",
            "title",
            "description",
            "primary_domain",
            "primary_domain_code",
            "primary_domain_name",
            "primary_band_code",
            "status",
            "objectives_count",
            "published_lessons_count",
        ]

    def get_primary_band_code(self, obj: Topic) -> str | None:
        primary = next((m for m in obj.level_mappings.all() if m.is_primary), None)
        if primary:
            return primary.band.code
        first = obj.level_mappings.first()
        return first.band.code if first else None

    def get_objectives_count(self, obj: Topic) -> int:
        return obj.objectives.count()

    def get_published_lessons_count(self, obj: Topic) -> int:
        return obj.lessons.filter(published_version__isnull=False).count()


class TopicDetailSerializer(TopicListSerializer):
    level_mappings = TopicLevelMappingSerializer(many=True, read_only=True)
    domain_mappings = TopicDomainMappingSerializer(many=True, read_only=True)
    objectives = LearningObjectiveSerializer(many=True, read_only=True)
    prerequisites = PrerequisiteSerializer(source="prerequisite_links", many=True, read_only=True)

    class Meta(TopicListSerializer.Meta):
        fields = TopicListSerializer.Meta.fields + [
            "competency",
            "common_misconceptions",
            "metadata",
            "level_mappings",
            "domain_mappings",
            "objectives",
            "prerequisites",
        ]


class LessonBlockSerializer(serializers.ModelSerializer):
    resource_title = serializers.CharField(source="resource.title", read_only=True, allow_null=True)

    class Meta:
        model = LessonBlock
        fields = ["id", "lesson_version", "block_type", "sequence", "content", "resource", "resource_title"]
        read_only_fields = ["lesson_version"]

    def validate(self, attrs):
        block_type = attrs.get("block_type") or (self.instance.block_type if self.instance else None)
        content = attrs.get("content") if "content" in attrs else (self.instance.content if self.instance else {})
        validate_block_content(block_type, content)
        return attrs


class LessonVersionSerializer(serializers.ModelSerializer):
    blocks = LessonBlockSerializer(many=True, read_only=True)
    objectives = serializers.SerializerMethodField()
    lesson_code = serializers.CharField(source="lesson.code", read_only=True)

    class Meta:
        model = LessonVersion
        fields = [
            "id",
            "lesson",
            "lesson_code",
            "version_number",
            "title",
            "summary",
            "language_policy",
            "status",
            "published_at",
            "references",
            "editorial_notes",
            "objectives",
            "blocks",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "version_number", "status", "published_at", "created_at", "updated_at"]

    def get_objectives(self, obj: LessonVersion):
        objs = [lo.objective for lo in obj.lesson_objectives.select_related("objective").all()]
        return LearningObjectiveSerializer(objs, many=True).data


class LessonListSerializer(serializers.ModelSerializer):
    topic_code = serializers.CharField(source="topic.code", read_only=True)
    topic_title = serializers.CharField(source="topic.title", read_only=True)
    domain_code = serializers.CharField(source="topic.primary_domain.code", read_only=True)
    band_code = serializers.CharField(source="module.band.code", read_only=True, allow_null=True)
    module_code = serializers.CharField(source="module.code", read_only=True, allow_null=True)
    published_version_number = serializers.IntegerField(
        source="published_version.version_number", read_only=True, allow_null=True
    )
    title = serializers.SerializerMethodField()

    class Meta:
        model = Lesson
        fields = [
            "id",
            "code",
            "title",
            "topic",
            "topic_code",
            "topic_title",
            "domain_code",
            "band_code",
            "module",
            "module_code",
            "estimated_minutes",
            "sequence",
            "status",
            "published_version",
            "published_version_number",
        ]

    def get_title(self, obj: Lesson) -> str:
        if obj.published_version:
            return obj.published_version.title
        latest = obj.versions.first()
        return latest.title if latest else obj.topic.title


class LearnerLessonDetailSerializer(serializers.ModelSerializer):
    topic_code = serializers.CharField(source="topic.code", read_only=True)
    domain_code = serializers.CharField(source="topic.primary_domain.code", read_only=True)
    band_code = serializers.CharField(source="module.band.code", read_only=True, allow_null=True)
    version = serializers.SerializerMethodField()
    exercises = serializers.SerializerMethodField()
    related_vocabulary = serializers.SerializerMethodField()
    next_lesson = serializers.SerializerMethodField()

    class Meta:
        model = Lesson
        fields = [
            "id",
            "code",
            "topic",
            "topic_code",
            "domain_code",
            "band_code",
            "module",
            "estimated_minutes",
            "status",
            "version",
            "exercises",
            "related_vocabulary",
            "next_lesson",
        ]

    def get_version(self, obj: Lesson):
        if not obj.published_version:
            return None
        return LessonVersionSerializer(obj.published_version).data

    def get_exercises(self, obj: Lesson):
        if not obj.published_version or not hasattr(obj.published_version, "exercises"):
            return []
        from apps.exercises.serializers import LearnerExerciseListSerializer

        return LearnerExerciseListSerializer(
            obj.published_version.exercises.filter(status="PUBLISHED").order_by("sequence"),
            many=True,
        ).data

    def get_related_vocabulary(self, obj: Lesson):
        from apps.vocabulary.models import LexicalSense

        senses = list(
            LexicalSense.objects.filter(topic=obj.topic, entry__status="PUBLISHED")
            .select_related("entry", "level")
            .prefetch_related("entry__pronunciations", "collocations")[:12]
        )
        if len(senses) < 4:
            primary_mapping = obj.topic.level_mappings.filter(is_primary=True).first()
            if primary_mapping:
                existing_ids = {s.id for s in senses}
                extra = list(
                    LexicalSense.objects.filter(level=primary_mapping.band, entry__status="PUBLISHED")
                    .exclude(id__in=existing_ids)
                    .select_related("entry", "level")
                    .prefetch_related("entry__pronunciations", "collocations")[: 8 - len(senses)]
                )
                senses.extend(extra)

        results = []
        for s in senses:
            prons = {p.accent: p.ipa for p in s.entry.pronunciations.all()}
            first_col = s.collocations.first()
            results.append(
                {
                    "sense_id": str(s.id),
                    "entry_id": str(s.entry_id),
                    "lemma": s.entry.lemma,
                    "part_of_speech": s.part_of_speech,
                    "level": s.level.code if s.level else None,
                    "ipa_us": prons.get("en-US", ""),
                    "ipa_gb": prons.get("en-GB", ""),
                    "gloss_vi": s.gloss_vi,
                    "definition_en": s.definition_en,
                    "collocation": first_col.phrase if first_col else "",
                }
            )
        return results

    def get_next_lesson(self, obj: Lesson):
        from apps.curriculum.models import LEARNER_VISIBLE_STATUSES

        ordered = list(
            Lesson.objects.filter(
                status__in=LEARNER_VISIBLE_STATUSES,
                published_version__isnull=False,
            )
            .select_related("module__band", "published_version", "topic__primary_domain")
            .order_by("module__band__sequence", "topic__primary_domain__sequence", "sequence", "code")
        )
        for idx, item in enumerate(ordered):
            if item.id == obj.id and idx + 1 < len(ordered):
                nxt = ordered[idx + 1]
                return {
                    "id": str(nxt.id),
                    "code": nxt.code,
                    "title": nxt.published_version.title if nxt.published_version else nxt.topic.title,
                    "band_code": nxt.module.band.code if nxt.module else None,
                    "domain_code": nxt.topic.primary_domain.code,
                }
        return None


class ModuleSerializer(serializers.ModelSerializer):
    band_code = serializers.CharField(source="band.code", read_only=True)
    topics = serializers.SerializerMethodField()
    published_lessons_count = serializers.SerializerMethodField()

    class Meta:
        model = Module
        fields = [
            "id",
            "code",
            "band",
            "band_code",
            "title",
            "description",
            "sequence",
            "status",
            "published_lessons_count",
            "topics",
        ]

    def get_topics(self, obj: Module):
        mts = ModuleTopic.objects.filter(module=obj).select_related("topic", "topic__primary_domain").order_by("sequence")
        return [
            {
                "id": str(mt.topic.id),
                "code": mt.topic.code,
                "title": mt.topic.title,
                "domain_code": mt.topic.primary_domain.code,
                "status": mt.topic.status,
                "sequence": mt.sequence,
            }
            for mt in mts
        ]

    def get_published_lessons_count(self, obj: Module) -> int:
        return obj.lessons.filter(published_version__isnull=False).count()
