from rest_framework import serializers

from apps.vocabulary.models import (
    Collocation,
    LearnerLexicalState,
    LexicalEntry,
    LexicalExample,
    LexicalRelation,
    LexicalSense,
    PronunciationVariant,
    WordFamily,
)


class LexicalExampleSerializer(serializers.ModelSerializer):
    class Meta:
        model = LexicalExample
        fields = ["id", "sentence", "translation_vi", "source", "status"]


class PronunciationVariantSerializer(serializers.ModelSerializer):
    class Meta:
        model = PronunciationVariant
        fields = ["id", "accent", "ipa", "audio_resource"]


class CollocationSerializer(serializers.ModelSerializer):
    level_code = serializers.CharField(source="level.code", read_only=True, allow_null=True)

    class Meta:
        model = Collocation
        fields = ["id", "sense", "phrase", "pattern", "meaning", "level", "level_code"]


class LexicalRelationSerializer(serializers.ModelSerializer):
    target_lemma = serializers.CharField(source="target_sense.entry.lemma", read_only=True)
    target_gloss_vi = serializers.CharField(source="target_sense.gloss_vi", read_only=True)

    class Meta:
        model = LexicalRelation
        fields = ["id", "relation_type", "target_sense", "target_lemma", "target_gloss_vi"]


class LexicalSenseSerializer(serializers.ModelSerializer):
    level_code = serializers.CharField(source="level.code", read_only=True, allow_null=True)
    topic_code = serializers.CharField(source="topic.code", read_only=True, allow_null=True)
    examples = LexicalExampleSerializer(many=True, read_only=True)
    collocations = CollocationSerializer(many=True, read_only=True)
    outgoing_relations = LexicalRelationSerializer(many=True, read_only=True)
    learner_state = serializers.SerializerMethodField()

    class Meta:
        model = LexicalSense
        fields = [
            "id",
            "entry",
            "sense_number",
            "part_of_speech",
            "definition_en",
            "gloss_vi",
            "level",
            "level_code",
            "topic",
            "topic_code",
            "register",
            "domain_tag",
            "usage_note",
            "common_errors",
            "examples",
            "collocations",
            "outgoing_relations",
            "learner_state",
        ]

    def get_learner_state(self, obj: LexicalSense):
        request = self.context.get("request")
        if not request or not request.user.is_authenticated:
            return None
        st = LearnerLexicalState.objects.filter(user=request.user, sense=obj).first()
        if not st:
            return None
        return {
            "state": st.state,
            "recognition_score": st.recognition_score,
            "recall_score": st.recall_score,
            "spelling_score": st.spelling_score,
            "context_score": st.context_score,
            "interval_days": st.interval_days,
            "next_review_at": st.next_review_at.isoformat() if st.next_review_at else None,
        }


class LexicalEntryListSerializer(serializers.ModelSerializer):
    pronunciations = PronunciationVariantSerializer(many=True, read_only=True)
    senses_count = serializers.SerializerMethodField()
    primary_sense = serializers.SerializerMethodField()

    class Meta:
        model = LexicalEntry
        fields = [
            "id",
            "lemma",
            "normalized_lemma",
            "frequency_band",
            "source",
            "status",
            "pronunciations",
            "senses_count",
            "primary_sense",
        ]

    def get_senses_count(self, obj: LexicalEntry) -> int:
        return obj.senses.count()

    def get_primary_sense(self, obj: LexicalEntry):
        s = obj.senses.first()
        if not s:
            return None
        return {
            "id": str(s.id),
            "part_of_speech": s.part_of_speech,
            "gloss_vi": s.gloss_vi,
            "definition_en": s.definition_en,
            "level_code": s.level.code if s.level else None,
        }


class LexicalEntryDetailSerializer(LexicalEntryListSerializer):
    senses = LexicalSenseSerializer(many=True, read_only=True)
    word_family = serializers.SerializerMethodField()

    class Meta(LexicalEntryListSerializer.Meta):
        fields = LexicalEntryListSerializer.Meta.fields + ["license_type", "senses", "word_family"]

    def get_word_family(self, obj: LexicalEntry):
        links = WordFamily.objects.filter(root_entry=obj).select_related("member_entry")
        return [
            {
                "id": str(link.member_entry.id),
                "lemma": link.member_entry.lemma,
                "relation_type": link.relation_type,
            }
            for link in links
        ]
