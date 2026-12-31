from django.core.management.base import BaseCommand
from django.db import transaction

from apps.curriculum.models import ContentStatus, Lesson, Topic
from apps.exercises.models import Exercise, ExerciseType, Question, Rubric, RubricCriterion


class Command(BaseCommand):
    help = "Idempotently seeds starter rubrics and multi-type exercises for published lessons and skill workflows."

    @transaction.atomic
    def handle(self, *args, **options):
        # 1. Seed canonical Writing & Speaking & Pragmatics Rubrics (versioned)
        writing_rubric, _ = Rubric.objects.get_or_create(
            code="RUBRIC-WRITING-CORE",
            version=1,
            defaults={"name": "Core Writing Rubric (6 Criteria)", "skill": "WRI", "status": ContentStatus.PUBLISHED},
        )
        writing_criteria = [
            ("task_fulfilment", "Task Fulfilment", "Addresses prompt, purpose, and required points completely.", 1),
            ("organisation_cohesion", "Organisation & Cohesion", "Clear paragraphing, logical flow, and cohesive linking.", 2),
            ("grammar_control", "Grammar Control", "Accuracy and range of sentence structures for target level.", 3),
            ("lexical_range", "Lexical Range & Precision", "Appropriate, natural vocabulary and collocations.", 4),
            ("register_audience", "Register & Audience", "Tone and formality match the intended audience and genre.", 5),
            ("mechanics", "Mechanics", "Accurate spelling, capitalisation, and punctuation.", 6),
        ]
        for code, name, desc, seq in writing_criteria:
            RubricCriterion.objects.get_or_create(
                rubric=writing_rubric,
                code=code,
                defaults={"name": name, "description": desc, "weight": 1.0, "max_score": 5, "sequence": seq},
            )

        speaking_rubric, _ = Rubric.objects.get_or_create(
            code="RUBRIC-SPEAKING-CORE",
            version=1,
            defaults={"name": "Core Speaking Rubric (6 Criteria)", "skill": "SPE", "status": ContentStatus.PUBLISHED},
        )
        speaking_criteria = [
            ("task_interaction", "Task Fulfilment / Interaction", "Answers prompt clearly and stays relevant.", 1),
            ("fluency_coherence", "Fluency & Coherence", "Maintains steady flow with logical connectors.", 2),
            ("grammar", "Grammar", "Grammatical accuracy and control during live speech.", 3),
            ("vocabulary", "Vocabulary", "Accurate, natural word choice and chunks.", 4),
            ("pronunciation_intelligibility", "Pronunciation & Intelligibility", "Clear sounds, stress, and rhythm (assessed via audio/self-review, never transcript alone).", 5),
            ("interaction_strategies", "Interaction Strategies", "Repair, clarification, and natural turn-taking.", 6),
        ]
        for code, name, desc, seq in speaking_criteria:
            RubricCriterion.objects.get_or_create(
                rubric=speaking_rubric,
                code=code,
                defaults={"name": name, "description": desc, "weight": 1.0, "max_score": 5, "sequence": seq},
            )

        pragmatics_rubric, _ = Rubric.objects.get_or_create(
            code="RUBRIC-PRAGMATICS-CORE",
            version=1,
            defaults={"name": "Communication & Pragmatics Rubric", "skill": "COM", "status": ContentStatus.PUBLISHED},
        )
        for code, name, desc, seq in [
            ("appropriateness", "Pragmatic Appropriateness", "Matches relationship, power distance, and social norms.", 1),
            ("register_tone", "Register & Tone", "Politeness, hedging, and formality level suit the context.", 2),
            ("effectiveness", "Communicative Effectiveness", "Achieves communicative goal clearly without causing unintended friction.", 3),
        ]:
            RubricCriterion.objects.get_or_create(
                rubric=pragmatics_rubric,
                code=code,
                defaults={"name": name, "description": desc, "weight": 1.0, "max_score": 5, "sequence": seq},
            )

        # 2. Seed objective exercises attached to starter published lessons
        lesson_exercises = [
            (
                "PREA1-GRA-001-L01",
                "PREA1-GRA-001-EX01",
                ExerciseType.SINGLE_CHOICE,
                "Practice: Subject Pronouns & Basic Word Order",
                "Choose or type the correct subject pronoun and complete each sentence.",
                [
                    (
                        1,
                        ExerciseType.SINGLE_CHOICE,
                        "___ is raining outside today.",
                        {"options": [{"id": "a", "label": "He"}, {"id": "b", "label": "It"}, {"id": "c", "label": "They"}, {"id": "d", "label": "(no word needed)"}]},
                        {"correct_option": "b"},
                        1.0,
                        "Use the dummy subject 'It' for weather in English.",
                        "R",
                    ),
                    (
                        2,
                        ExerciseType.ERROR_CORRECTION,
                        "Fix the capitalization/pronoun error: 'i study english every day.' -> Write the corrected pronoun for 'i'.",
                        {"hint": "The first-person singular pronoun is always capitalized."},
                        {"accepted_answers": ["I", "I study English every day."]},
                        1.0,
                        "The pronoun 'I' is always capitalized in English.",
                        "U",
                    ),
                    (
                        3,
                        ExerciseType.ORDERING,
                        "Put the words in standard Subject + Verb + Object order.",
                        {"items": ["English", "study", "We"]},
                        {"order": ["We", "study", "English"]},
                        2.0,
                        "Standard declarative English order is Subject (We) + Verb (study) + Object (English).",
                        "A",
                    ),
                ],
            ),
            (
                "A1-GRA-001-L01",
                "A1-GRA-001-EX01",
                ExerciseType.FILL_BLANK,
                "Practice: am / is / are in Context",
                "Complete statements, negatives, and questions with the correct form of 'be'.",
                [
                    (
                        1,
                        ExerciseType.SINGLE_CHOICE,
                        "My parents ___ from Hue.",
                        {"options": [{"id": "am", "label": "am"}, {"id": "is", "label": "is"}, {"id": "are", "label": "are"}]},
                        {"correct_option": "are"},
                        1.0,
                        "'My parents' is plural (they), so use 'are'.",
                        "R",
                    ),
                    (
                        2,
                        ExerciseType.FILL_BLANK,
                        "She ___ (not) busy right now.",
                        {"placeholder": "Type the negative form of 'be'"},
                        {"accepted_answers": ["is not", "isn't"]},
                        1.0,
                        "With 'she', use 'is not' or the contraction 'isn't'.",
                        "U",
                    ),
                    (
                        3,
                        ExerciseType.TRUE_FALSE,
                        "Is this sentence grammatically correct? 'I very happy today.'",
                        {},
                        {"correct": False},
                        1.0,
                        "Incorrect — English requires 'am' before the adjective 'happy': 'I am very happy today.'",
                        "U",
                    ),
                    (
                        4,
                        ExerciseType.MATCHING,
                        "Match each subject with the correct form of 'be'.",
                        {"left": ["I", "He", "They"], "right": ["am", "is", "are"]},
                        {"pairs": {"I": "am", "He": "is", "They": "are"}},
                        2.0,
                        "I am, He is, They are.",
                        "A",
                    ),
                ],
            ),
            (
                "B1-GRA-001-L01",
                "B1-GRA-001-EX01",
                ExerciseType.FILL_BLANK,
                "Practice: Present Perfect Simple vs Continuous",
                "Decide whether result/state (Simple) or duration/ongoing activity (Continuous) fits best.",
                [
                    (
                        1,
                        ExerciseType.SINGLE_CHOICE,
                        "I ___ three emails already this morning.",
                        {"options": [{"id": "a", "label": "have sent"}, {"id": "b", "label": "have been sending"}]},
                        {"correct_option": "a"},
                        1.0,
                        "Use Present Perfect Simple when highlighting a completed quantity ('three emails').",
                        "U",
                    ),
                    (
                        2,
                        ExerciseType.FILL_BLANK,
                        "She has worked at this hospital ___ 2021.",
                        {"placeholder": "for or since"},
                        {"accepted_answers": ["since"]},
                        1.0,
                        "Use 'since' before a specific starting point in time (2021).",
                        "R",
                    ),
                    (
                        3,
                        ExerciseType.MULTI_SELECT,
                        "Select ALL verbs that are normally stative and avoid the continuous form.",
                        {"options": [{"id": "know", "label": "know"}, {"id": "run", "label": "run"}, {"id": "belong", "label": "belong"}, {"id": "write", "label": "write"}]},
                        {"correct_options": ["know", "belong"]},
                        2.0,
                        "'know' and 'belong' are stative verbs, normally used in Simple forms.",
                        "U",
                    ),
                    (
                        4,
                        ExerciseType.ERROR_CORRECTION,
                        "Correct the error: 'He has been knowing Linh for ten years.'",
                        {"placeholder": "Write the corrected full sentence"},
                        {"accepted_answers": ["He has known Linh for ten years."]},
                        2.0,
                        "'know' is a stative verb -> 'He has known Linh for ten years.'",
                        "A",
                    ),
                ],
            ),
            (
                "B2-GRA-001-L01",
                "B2-GRA-001-EX01",
                ExerciseType.FILL_BLANK,
                "Practice: Third & Mixed Conditionals",
                "Apply accurate counterfactual tenses across past and present time references.",
                [
                    (
                        1,
                        ExerciseType.SINGLE_CHOICE,
                        "If we ___ the backups last week, the data would still be intact today.",
                        {"options": [{"id": "a", "label": "verified"}, {"id": "b", "label": "had verified"}, {"id": "c", "label": "would have verified"}]},
                        {"correct_option": "b"},
                        1.0,
                        "A mixed conditional uses Past Perfect ('had verified') in the if-clause for an unreal past condition.",
                        "U",
                    ),
                    (
                        2,
                        ExerciseType.SHORT_ANSWER,
                        "Rewrite using formal inversion (omit 'if'): 'If I had realized the risk, I would have paused the launch.' -> Start with 'Had...'",
                        {"placeholder": "Had I ..."},
                        {"accepted_answers": ["Had I realized the risk, I would have paused the launch.", "Had I realised the risk, I would have paused the launch."]},
                        2.0,
                        "Formal third conditional inversion fronts 'Had' before the subject and removes 'if'.",
                        "A",
                    ),
                ],
            ),
        ]

        for lesson_code, ex_code, ex_type, title, instr, qs in lesson_exercises:
            lesson = Lesson.objects.select_related("published_version", "topic").filter(code=lesson_code).first()
            if not lesson or not lesson.published_version:
                continue
            ex, _ = Exercise.objects.update_or_create(
                code=ex_code,
                defaults={
                    "lesson_version": lesson.published_version,
                    "topic": lesson.topic,
                    "exercise_type": ex_type,
                    "title": title,
                    "instructions": instr,
                    "sequence": 1,
                    "scoring_config": {"partial_credit": True, "case_sensitive": False, "ignore_punctuation": True},
                    "status": ContentStatus.PUBLISHED,
                },
            )
            ex.objectives.set(lesson.topic.objectives.all())
            first_obj = lesson.topic.objectives.first()
            for seq, qtype, prompt, payload, key, pts, expl, dim in qs:
                Question.objects.update_or_create(
                    exercise=ex,
                    sequence=seq,
                    defaults={
                        "question_type": qtype,
                        "prompt": prompt,
                        "payload": payload,
                        "answer_key": key,
                        "points": pts,
                        "explanation": expl,
                        "objective": first_obj,
                        "cognitive_dimension": dim,
                    },
                )

        # 3. Seed dedicated Skill Workflow Exercises (Listening, Reading, Writing, Speaking, Pronunciation, Communication)
        skill_specs = [
            (
                "A1-LIS-001",
                "LIS-A1-001",
                ExerciseType.LISTENING_COMPREHENSION,
                "Listening: Arriving at a Language Workshop",
                "Listen first without reading the transcript, answer the gist and detail questions, then reveal the transcript to check evidence.",
                {
                    "accent": "International English (Clear Slow)",
                    "duration_seconds": 35,
                    "speaker": "Workshop Coordinator",
                    "transcript": (
                        "Good morning everyone and welcome to the Hanoi English Workshop. "
                        "My name is Claire. Today's first session starts at 9:15 in Room 204 on the second floor. "
                        "Please bring a notebook and a pen. Coffee and tea are available near the main entrance during the break at 10:30."
                    ),
                    "audio_fallback_note": "Browser speech synthesis preview is available if no studio MP3 asset is attached yet.",
                },
                None,
                [
                    (1, ExerciseType.LISTENING_COMPREHENSION, "What time does the first session start?", {"options": [{"id": "a", "label": "9:00"}, {"id": "b", "label": "9:15"}, {"id": "c", "label": "10:30"}]}, {"correct_option": "b"}, 1.0, "Claire states: 'Today's first session starts at 9:15 in Room 204.'", "R"),
                    (2, ExerciseType.LISTENING_COMPREHENSION, "Where is Room 204 located?", {"options": [{"id": "a", "label": "Ground floor"}, {"id": "b", "label": "Second floor"}, {"id": "c", "label": "Near the main entrance"}]}, {"correct_option": "b"}, 1.0, "She specifies Room 204 is on the second floor.", "U"),
                ],
            ),
            (
                "B1-REA-001",
                "REA-B1-001",
                ExerciseType.READING_COMPREHENSION,
                "Reading: Why Spaced Retrieval Beats Passive Re-Reading",
                "Read the passage carefully, highlight or review vocabulary annotations, and answer the comprehension and inference questions.",
                {
                    "genre": "Informational Article",
                    "level": "B1",
                    "passage": (
                        "Many learners assume that reading a grammar summary three times in one evening guarantees long-term memory. "
                        "In practice, passive re-reading creates a feeling of familiarity rather than durable recall. "
                        "When you close the notes and try to retrieve an answer after a delay of one day, three days, and one week, "
                        "the mental effort strengthens memory pathways far more effectively. "
                        "Even making a small mistake during retrieval—followed immediately by clear feedback—helps your brain correct the error on the next review."
                    ),
                    "annotations": [
                        {"term": "durable recall", "gloss_vi": "khả năng nhớ lại bền vững"},
                        {"term": "retrieval", "gloss_vi": "truy xuất / tự nhớ lại kiến thức"},
                        {"term": "familiarity", "gloss_vi": "cảm giác quen mắt"},
                    ],
                },
                None,
                [
                    (1, ExerciseType.READING_COMPREHENSION, "According to the passage, why can passive re-reading be misleading?", {"options": [{"id": "a", "label": "It takes too many weeks to finish."}, {"id": "b", "label": "It creates a feeling of familiarity rather than durable recall."}, {"id": "c", "label": "It prevents learners from reading grammar notes."}]}, {"correct_option": "b"}, 1.0, "Sentence 2 states explicitly that passive re-reading creates familiarity rather than durable recall.", "U"),
                    (2, ExerciseType.READING_COMPREHENSION, "What makes mistakes during spaced retrieval useful?", {"options": [{"id": "a", "label": "When followed by clear feedback, they help correct errors on later reviews."}, {"id": "b", "label": "They mean the learner should stop reviewing."}, {"id": "c", "label": "They eliminate the need for any practice."}]}, {"correct_option": "a"}, 1.0, "The final sentence notes that mistakes followed immediately by clear feedback help correct errors.", "U"),
                ],
            ),
            (
                "B1-WRI-001",
                "WRI-B1-001",
                ExerciseType.WRITING_RESPONSE,
                "Writing: Workplace Email — Proposing a Schedule Change",
                "Write a polite, clear email (90–140 words) to your project manager proposing to move Thursday's team review meeting to Friday morning.",
                {
                    "genre": "Semi-formal Workplace Email",
                    "audience": "Project Manager",
                    "purpose": "Request a schedule change with a clear reason and propose two alternative times.",
                    "min_words": 80,
                    "max_words": 160,
                    "checklist": [
                        "Clear subject line and polite greeting",
                        "Reason for requesting the change",
                        "Two concrete alternative time slots",
                        "Polite closing",
                    ],
                },
                writing_rubric,
                [],
            ),
            (
                "B1-SPE-001",
                "SPE-B1-001",
                ExerciseType.SPEAKING_RESPONSE,
                "Speaking: Explaining a Personal Learning Routine",
                "Speak for 45–90 seconds explaining how you organize your daily study or work schedule and one challenge you want to improve.",
                {
                    "audience": "Study Partner",
                    "purpose": "Describe routine and justify one improvement plan",
                    "recommended_seconds": 60,
                    "guiding_points": [
                        "When do you usually study or work best?",
                        "What tools or habits help you stay consistent?",
                        "What one change would improve your progress next month?",
                    ],
                    "pronunciation_disclaimer": "Transcript alone is NOT a pronunciation score. Review your own audio playback against the rubric.",
                },
                speaking_rubric,
                [],
            ),
            (
                "A1-PRO-001",
                "PRO-A1-001",
                ExerciseType.PRONUNCIATION_RECORDING,
                "Pronunciation: Short /ɪ/ vs Long /iː/ Minimal Pairs",
                "Listen to the contrast, discriminate the sounds, record yourself, replay and compare honestly.",
                {
                    "target_contrast": "/ɪ/ vs /iː/",
                    "minimal_pairs": [
                        {"word_a": "ship", "ipa_a": "/ʃɪp/", "word_b": "sheep", "ipa_b": "/ʃiːp/"},
                        {"word_a": "live", "ipa_a": "/lɪv/", "word_b": "leave", "ipa_b": "/liːv/"},
                        {"word_a": "sit", "ipa_a": "/sɪt/", "word_b": "seat", "ipa_b": "/siːt/"},
                    ],
                    "sentence_drill": "Please sit in the front seat while we watch the ship leave.",
                    "intelligibility_note": "Focus on clear vowel quality and length contrast; multiple international accents are valid.",
                },
                speaking_rubric,
                [],
            ),
            (
                "B1-COM-001",
                "COM-B1-001",
                ExerciseType.ROLE_PLAY,
                "Communication: Tactfully Disagreeing in a Project Meeting",
                "Read the workplace context and craft a diplomatic response that raises a timeline concern without sounding abrupt.",
                {
                    "context": "Your teammate suggests shipping a major update tomorrow without running QA tests so the team looks fast.",
                    "relationship": "Peer colleague in a product meeting (moderate formality, collaborative tone)",
                    "power_distance": "Equal peers with manager listening",
                    "register": "Professional, collaborative, face-saving",
                    "goal": "Raise the risk of skipping QA and propose a realistic 24-hour testing window.",
                    "alternative_expressions": [
                        {"register": "Diplomatic / Collaborative", "phrase": "I see why getting this out quickly is appealing; at the same time, could we reserve a day for QA so we don't risk regressions?"},
                        {"register": "Direct / Neutral", "phrase": "I understand the urgency, but skipping QA carries a high risk. I recommend we test first and release on Thursday."},
                        {"register": "Too Abrupt (Avoid in collaborative settings)", "phrase": "That's a bad idea. We obviously cannot release without testing."},
                    ],
                },
                pragmatics_rubric,
                [],
            ),
        ]

        for topic_code, ex_code, ex_type, title, instr, payload, rubric, qs in skill_specs:
            topic = Topic.objects.filter(code=topic_code).first()
            ex, _ = Exercise.objects.update_or_create(
                code=ex_code,
                defaults={
                    "topic": topic,
                    "exercise_type": ex_type,
                    "title": title,
                    "instructions": instr,
                    "payload": payload,
                    "rubric": rubric,
                    "scoring_config": {"partial_credit": True},
                    "status": ContentStatus.PUBLISHED,
                },
            )
            if topic:
                ex.objectives.set(topic.objectives.all())
                first_obj = topic.objectives.first()
            else:
                first_obj = None
            for seq, qtype, prompt, qpayload, key, pts, expl, dim in qs:
                Question.objects.update_or_create(
                    exercise=ex,
                    sequence=seq,
                    defaults={
                        "question_type": qtype,
                        "prompt": prompt,
                        "payload": qpayload,
                        "answer_key": key,
                        "points": pts,
                        "explanation": expl,
                        "objective": first_obj,
                        "cognitive_dimension": dim,
                    },
                )

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded {Rubric.objects.count()} rubrics, {Exercise.objects.count()} exercises, {Question.objects.count()} questions."
            )
        )
