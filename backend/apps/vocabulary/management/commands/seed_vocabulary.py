from django.core.management.base import BaseCommand
from django.db import transaction

from apps.curriculum.models import CEFRBand, ContentStatus, Topic
from apps.vocabulary.models import (
    Collocation,
    LexicalEntry,
    LexicalExample,
    LexicalRelation,
    LexicalSense,
    PronunciationVariant,
    WordFamily,
)

VOCAB_ENTRIES = [
    {
        "lemma": "book",
        "frequency_band": "Top 1000",
        "pronunciations": [("en-US", "/bʊk/"), ("en-GB", "/bʊk/")],
        "senses": [
            {
                "sense_number": 1,
                "pos": "noun",
                "level": "Pre-A1",
                "topic": "PREA1-VOC-001",
                "gloss_vi": "quyển sách",
                "definition_en": "A written or printed work consisting of pages bound together.",
                "register": "neutral",
                "usage_note": "Countable noun: a book, two books.",
                "examples": [("Open your book to page five.", "Hãy mở sách ra trang năm.")],
                "collocations": [("read a book", "verb + noun", "đọc sách")],
            },
            {
                "sense_number": 2,
                "pos": "verb",
                "level": "A2",
                "topic": "A2-VOC-001",
                "gloss_vi": "đặt chỗ trước (vé, phòng, bàn)",
                "definition_en": "To arrange in advance to have a seat, room, ticket, or table reserved.",
                "register": "neutral",
                "usage_note": "Commonly used for flights, hotels, and restaurants (synonym: reserve).",
                "examples": [("We booked a hotel near the train station.", "Chúng tôi đã đặt trước một khách sạn gần ga tàu.")],
                "collocations": [("book a flight", "verb + noun", "đặt vé máy bay"), ("book in advance", "verb + prep", "đặt trước")],
            },
        ],
    },
    {
        "lemma": "make",
        "frequency_band": "Top 500",
        "pronunciations": [("en-US", "/meɪk/"), ("en-GB", "/meɪk/")],
        "senses": [
            {
                "sense_number": 1,
                "pos": "verb",
                "level": "A1",
                "topic": "A1-VOC-001",
                "gloss_vi": "tạo ra, làm ra, đưa ra (quyết định/lỗi)",
                "definition_en": "To produce, create, or cause something to happen; forms key collocations.",
                "register": "neutral",
                "usage_note": "Avoid confusing 'make' and 'do': use 'make a mistake / make a decision / make progress', NOT 'do a mistake'.",
                "common_errors": [{"wrong": "do a mistake", "correct": "make a mistake"}],
                "examples": [("Making mistakes is a normal part of learning.", "Mắc lỗi là một phần bình thường của việc học.")],
                "collocations": [("make a decision", "verb + noun", "đưa ra quyết định"), ("make progress", "verb + noun", "tiến bộ")],
            }
        ],
    },
    {
        "lemma": "suggest",
        "frequency_band": "Top 2000",
        "pronunciations": [("en-US", "/səɡˈdʒest/"), ("en-GB", "/səˈdʒest/")],
        "senses": [
            {
                "sense_number": 1,
                "pos": "verb",
                "level": "B1",
                "topic": "B1-VOC-001",
                "gloss_vi": "đề xuất, gợi ý",
                "definition_en": "To put forward an idea or plan for someone to consider.",
                "register": "neutral",
                "usage_note": "Use 'suggest + V-ing' or 'suggest that + S + V-base'. NEVER use 'suggest someone to do something'.",
                "common_errors": [{"wrong": "I suggest you to check the schedule.", "correct": "I suggest checking the schedule. / I suggest that you check the schedule."}],
                "examples": [("She suggested moving the review to Friday morning.", "Cô ấy đề xuất chuyển buổi rà soát sang sáng thứ Sáu.")],
                "collocations": [("strongly suggest", "adv + verb", "đề xuất mạnh mẽ")],
            }
        ],
    },
    {
        "lemma": "mitigate",
        "frequency_band": "Academic / Professional",
        "pronunciations": [("en-US", "/ˈmɪt.ə.ɡeɪt/"), ("en-GB", "/ˈmɪt.ɪ.ɡeɪt/")],
        "senses": [
            {
                "sense_number": 1,
                "pos": "verb",
                "level": "C1",
                "topic": "C1-VOC-001",
                "gloss_vi": "giảm nhẹ (rủi ro, tác động tiêu cực)",
                "definition_en": "To make something harmful, unpleasant, or bad less severe or less likely.",
                "register": "formal",
                "usage_note": "Almost always collocates with negative nouns (risk, impact, damage) — an example of semantic prosody.",
                "examples": [("Automated backups help mitigate the risk of accidental data loss.", "Sao lưu tự động giúp giảm nhẹ rủi ro mất dữ liệu ngoài ý muốn.")],
                "collocations": [("mitigate risk", "verb + noun", "giảm nhẹ rủi ro"), ("mitigating factor", "adj + noun", "yếu tố giảm nhẹ")],
            }
        ],
    },
    {
        "lemma": "nuance",
        "frequency_band": "Advanced / C1-C2",
        "pronunciations": [("en-US", "/ˈnuː.ɑːns/"), ("en-GB", "/ˈnjuː.ɑːns/")],
        "senses": [
            {
                "sense_number": 1,
                "pos": "noun",
                "level": "C2",
                "topic": "C2-VOC-001",
                "gloss_vi": "sắc thái tinh tế (về nghĩa, giọng điệu)",
                "definition_en": "A subtle difference in meaning, tone, expression, or feeling.",
                "register": "formal",
                "usage_note": "Often paired with verbs like 'capture', 'convey', 'appreciate', or 'miss'.",
                "examples": [("A literal translation often misses the pragmatic nuance of an ironic remark.", "Một bản dịch sát từng chữ thường bỏ lỡ sắc thái ngữ dụng của một câu nói mỉa mai.")],
                "collocations": [("subtle nuance", "adj + noun", "sắc thái tinh tế"), ("convey nuance", "verb + noun", "truyền tải sắc thái")],
            }
        ],
    },
    {
        "lemma": "suggestion",
        "frequency_band": "Top 2000",
        "pronunciations": [("en-US", "/səɡˈdʒes.tʃən/"), ("en-GB", "/səˈdʒes.tʃən/")],
        "senses": [
            {
                "sense_number": 1,
                "pos": "noun",
                "level": "B1",
                "topic": "B1-VOC-001",
                "gloss_vi": "lời đề xuất, gợi ý",
                "definition_en": "An idea or plan put forward for consideration.",
                "register": "neutral",
                "examples": [("Thank you for your helpful suggestion.", "Cảm ơn lời gợi ý hữu ích của bạn.")],
                "collocations": [("make a suggestion", "verb + noun", "đưa ra gợi ý")],
            }
        ],
    },
]


class Command(BaseCommand):
    help = "Idempotently seeds curated multi-sense vocabulary entries, IPA, examples, collocations, and word families."

    @transaction.atomic
    def handle(self, *args, **options):
        bands = {b.code: b for b in CEFRBand.objects.all()}
        topics = {t.code: t for t in Topic.objects.all()}
        entries_map = {}

        for item in VOCAB_ENTRIES:
            entry, _ = LexicalEntry.objects.update_or_create(
                normalized_lemma=item["lemma"].lower(),
                language="en",
                defaults={
                    "lemma": item["lemma"],
                    "frequency_band": item.get("frequency_band", ""),
                    "status": ContentStatus.PUBLISHED,
                },
            )
            entries_map[entry.normalized_lemma] = entry

            for accent, ipa in item.get("pronunciations", []):
                PronunciationVariant.objects.get_or_create(
                    entry=entry, accent=accent, defaults={"ipa": ipa}
                )

            for s in item.get("senses", []):
                sense, _ = LexicalSense.objects.update_or_create(
                    entry=entry,
                    sense_number=s["sense_number"],
                    defaults={
                        "part_of_speech": s["pos"],
                        "definition_en": s["definition_en"],
                        "gloss_vi": s["gloss_vi"],
                        "level": bands.get(s.get("level")),
                        "topic": topics.get(s.get("topic")),
                        "register": s.get("register", "neutral"),
                        "usage_note": s.get("usage_note", ""),
                        "common_errors": s.get("common_errors", []),
                    },
                )
                for sent, tr_vi in s.get("examples", []):
                    LexicalExample.objects.get_or_create(
                        sense=sense, sentence=sent, defaults={"translation_vi": tr_vi}
                    )
                for phrase, pattern, meaning in s.get("collocations", []):
                    Collocation.objects.get_or_create(
                        sense=sense,
                        phrase=phrase,
                        defaults={"pattern": pattern, "meaning": meaning, "level": bands.get(s.get("level"))},
                    )

        # Word family link: suggest -> suggestion
        if "suggest" in entries_map and "suggestion" in entries_map:
            WordFamily.objects.get_or_create(
                root_entry=entries_map["suggest"],
                member_entry=entries_map["suggestion"],
                relation_type="noun",
            )

        # Relation link: book (v) <-> make (example relation for testing multi-sense/relation)
        s_book = LexicalSense.objects.filter(entry__normalized_lemma="book", sense_number=2).first()
        s_make = LexicalSense.objects.filter(entry__normalized_lemma="make", sense_number=1).first()
        if s_book and s_make:
            LexicalRelation.objects.get_or_create(
                source_sense=s_book, target_sense=s_make, relation_type=LexicalRelation.RelationType.RELATED
            )

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded {LexicalEntry.objects.count()} lexical entries, {LexicalSense.objects.count()} senses, {Collocation.objects.count()} collocations."
            )
        )
