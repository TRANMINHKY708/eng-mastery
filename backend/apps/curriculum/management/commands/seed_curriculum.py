from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone

from apps.curriculum.models import (
    CEFRBand,
    Competency,
    ContentStatus,
    Domain,
    LearningObjective,
    Lesson,
    LessonBlock,
    LessonObjective,
    LessonVersion,
    Module,
    ModuleTopic,
    Topic,
    TopicDomainMapping,
    TopicLevelMapping,
)
from apps.curriculum.services import add_prerequisite


BANDS_DATA = [
    ("Pre-A1", "Pre-A1 Foundation", 1, "Zero-start foundation: letters, core sounds, basic words, classroom commands, and minimal sentences."),
    ("A1", "A1 Breakthrough", 2, "Basic everyday communication about self, needs, family, routines, and immediate surroundings."),
    ("A2", "A2 Waystage", 3, "Routine exchanges, describing past events, plans, health, travel, and simple opinions."),
    ("B1", "B1 Threshold", 4, "Independent user on familiar topics: explaining views, handling travel/work situations, connected discourse."),
    ("B2", "B2 Vantage", 5, "Complex ideas, structured argument, discussion, professional/academic comprehension and production."),
    ("C1", "C1 Operational Proficiency", 6, "Flexible, precise language in demanding academic, professional, and social contexts."),
    ("C2", "C2 Mastery", 7, "Nuance, implication, rhetoric, stylistic precision, and spontaneous complex discourse."),
]

DOMAINS_DATA = [
    ("GRA", "Grammar", "Morphology, syntax, tense/aspect, clauses, and grammatical precision.", 1),
    ("VOC", "Vocabulary", "Lemmas, senses, collocations, lexical chunks, register, and word formation.", 2),
    ("PRO", "Pronunciation", "Phonemes, IPA, word/sentence stress, weak forms, connected speech, and intonation.", 3),
    ("LIS", "Listening", "Gist, detail, inference, speaker stance, varied accents, and authentic spoken input.", 4),
    ("SPE", "Speaking", "Interaction, narration, argumentation, fluency, coherence, and repair strategies.", 5),
    ("REA", "Reading", "Skimming, scanning, detail, inference, cohesion, rhetoric, and critical synthesis.", 6),
    ("WRI", "Writing", "Sentences, paragraphs, emails, essays, reports, cohesion, revision, and register.", 7),
    ("COM", "Communication & Pragmatics", "Politeness, speech acts, register, diplomacy, implication, and cross-cultural interaction.", 8),
]

# Complete 7 x 8 catalog inventory aligned with 02_CURRICULUM_MASTER_CATALOG.md
CATALOG_TOPICS: dict[tuple[str, str], list[tuple[str, str, str, list[str]]]] = {
    # Pre-A1
    ("Pre-A1", "GRA"): [
        ("PREA1-GRA-001", "Alphabet, Basic Word Order & Subject Pronouns", "Introduces SVO order and I/you/he/she/it/we/they for zero-start learners.", [
            "Recognize the 26 English letters and match uppercase/lowercase pairs.",
            "Identify subject pronouns (I, you, he, she, it, we, they) in minimal clauses.",
            "Build simple Subject + Verb sentences without omitting the subject.",
        ]),
        ("PREA1-GRA-002", "Verb 'be' (am/is/are) Affirmative & Basic Nouns", "Minimal identification statements with am/is/are, this/that, and singular/plural nouns.", [
            "Select am, is, or are accurately with subject pronouns.",
            "Use this/that to identify nearby and distant objects.",
            "Distinguish singular vs regular -s plural nouns.",
        ]),
    ],
    ("Pre-A1", "VOC"): [
        ("PREA1-VOC-001", "Alphabet, Numbers 0-20 & Classroom Objects", "High-frequency survival lexis for absolute beginners.", [
            "Spell own name using English letter names.",
            "Recognize and produce numbers 0 to 20.",
            "Name core classroom and personal objects.",
        ]),
    ],
    ("Pre-A1", "PRO"): [
        ("PREA1-PRO-001", "Letter Names, Core Sounds & Syllables", "Auditory discrimination of basic English sounds and syllable counting.", [
            "Distinguish easily confused letter names (e.g. A/E/I, B/P, G/J).",
            "Count syllables in short everyday words.",
        ]),
    ],
    ("Pre-A1", "LIS"): [
        ("PREA1-LIS-001", "Recognizing Names, Numbers & Classroom Commands", "Slow, clear single-turn spoken recognition for zero-start learners.", [
            "Recognize spelled names and spoken numbers 0-20.",
            "Respond accurately to core classroom commands (listen, repeat, open, write).",
        ]),
    ],
    ("Pre-A1", "SPE"): [
        ("PREA1-SPE-001", "Repeating Core Words & Saying Your Name", "Guided repetition and minimal self-identification responses.", [
            "State your name and basic greeting intelligibly.",
            "Repeat familiar high-frequency words with clear syllable boundaries.",
        ]),
    ],
    ("Pre-A1", "REA"): [
        ("PREA1-REA-001", "Reading Familiar Words, Labels & Signs", "Decoding everyday labels, classroom words, and public signs.", [
            "Match common printed signs (OPEN, EXIT, STOP, PUSH) to their meanings.",
            "Read familiar single words and short labels accurately.",
        ]),
    ],
    ("Pre-A1", "WRI"): [
        ("PREA1-WRI-001", "Writing Names, Basic Words & Word Spacing", "Accurate spelling, letter casing, and word spacing in minimal writing.", [
            "Write personal name and basic everyday words with correct capitalization.",
            "Separate words consistently with standard spacing.",
        ]),
    ],
    ("Pre-A1", "COM"): [
        ("PREA1-COM-001", "Greetings, Please/Thanks & Classroom Politeness", "Essential polite formulas for first interactions.", [
            "Use Hello/Hi/Goodbye appropriately by time and context.",
            "Use Please, Thank you, and Excuse me in simple interactions.",
        ]),
    ],
    # A1
    ("A1", "GRA"): [
        ("A1-GRA-001", "Verb 'be' Forms (Affirmative, Negative, Questions)", "Complete control of 'be' across statements, negatives, and yes/no + wh-questions.", [
            "Form affirmative and negative sentences with am/is/are and contractions.",
            "Ask and answer Yes/No and Wh- questions with 'be'.",
            "Avoid omitting 'be' before adjectives and nouns (common Vietnamese L1 transfer error).",
        ]),
        ("A1-GRA-002", "Present Simple & Present Continuous Foundations", "Contrasting routines/facts with actions happening right now.", [
            "Conjugate Present Simple including 3rd-person singular -s/-es and do/does.",
            "Form Present Continuous (be + V-ing) for actions in progress.",
        ]),
        ("A1-GRA-003", "Articles (a/an/the), Plurals, There is/are & Prepositions", "Core noun phrase grammar and spatial/temporal prepositions.", [
            "Choose a/an/the accurately in basic concrete contexts.",
            "Use there is/there are with basic place prepositions (in, on, under, next to).",
        ]),
    ],
    ("A1", "VOC"): [
        ("A1-VOC-001", "Personal Info, Family, Home & Daily Routines", "Core A1 lexical domains for describing everyday life.", [
            "Use key vocabulary for family, home rooms, meals, and daily schedules.",
            "Combine everyday verbs with routine nouns (have breakfast, go to work).",
        ]),
    ],
    ("A1", "PRO"): [
        ("A1-PRO-001", "Short vs Long Vowels, -s/-ed Endings & Word Stress", "Foundational intelligibility contrasts for Vietnamese learners.", [
            "Distinguish short /ɪ/ vs long /iː/ (ship/sheep) in minimal pairs.",
            "Pronounce plural/3rd-person -s (/s/, /z/, /ɪz/) clearly without dropping final consonants.",
        ]),
    ],
    ("A1", "LIS"): [
        ("A1-LIS-001", "Everyday Greetings, Personal Details & Short Conversations", "Comprehending slow, clear concrete dialogues.", [
            "Extract names, times, prices, and locations from short dialogues.",
            "Identify the speaker's basic request in a short conversation.",
        ]),
    ],
    ("A1", "SPE"): [
        ("A1-SPE-001", "Self-Introduction, Personal Q&A & Basic Needs", "Handling simple personal exchanges and asking for repetition.", [
            "Introduce yourself (name, city, job/study, hobbies) in 3-5 sentences.",
            "Ask simple questions and politely ask someone to repeat or speak slowly.",
        ]),
    ],
    ("A1", "REA"): [
        ("A1-REA-001", "Forms, Short Messages, Notices & Simple Descriptions", "Locating explicit factual details in short everyday texts.", [
            "Locate explicit time, date, and place details in short notices and messages.",
            "Understand basic personal profiles and simple descriptions.",
        ]),
    ],
    ("A1", "WRI"): [
        ("A1-WRI-001", "Simple Sentences, Forms & Short Notes", "Writing grammatically complete basic sentences with punctuation.", [
            "Write 4-6 accurate simple sentences introducing yourself and your routine.",
            "Use capital letters, full stops, and question marks consistently.",
        ]),
    ],
    ("A1", "COM"): [
        ("A1-COM-001", "Requests, Offers, Apologies & Turn-Taking", "Polite everyday transactions and conversational signals.", [
            "Make polite requests with 'Can I...?' and 'Could you...?'",
            "Respond appropriately to offers, apologies, and thanks.",
        ]),
    ],
    # A2
    ("A2", "GRA"): [
        ("A2-GRA-001", "Past Simple, Past Continuous & Present Perfect Intro", "Talking about completed past events, interrupted actions, and life experiences.", [
            "Contrast regular/irregular Past Simple with Past Continuous background actions.",
            "Use Present Perfect (have/has + V3) for life experiences and unfinished time.",
        ]),
        ("A2-GRA-002", "Future Forms, Comparatives, Quantifiers & Modals", "Expressing plans, comparisons, quantities, and obligation/advice.", [
            "Choose between will, going to, and Present Continuous for future plans/predictions.",
            "Use should/must/have to/might accurately for advice, obligation, and possibility.",
        ]),
    ],
    ("A2", "VOC"): [
        ("A2-VOC-001", "Travel, Work, Health, Services & Everyday Collocations", "Expanding beyond single words to verb-noun collocations and common phrasal verbs.", [
            "Use natural collocations for travel, health, and workplace routines.",
            "Recognize and use 15 high-frequency everyday phrasal verbs in context.",
        ]),
    ],
    ("A2", "PRO"): [
        ("A2-PRO-001", "IPA Introduction, Schwa /ə/, Consonant Clusters & Sentence Stress", "Using dictionary IPA and natural stress-timed rhythm.", [
            "Read core IPA vowel and consonant symbols to check dictionary pronunciations.",
            "Produce schwa /ə/ in unstressed syllables and avoid inserting extra vowels in clusters.",
        ]),
    ],
    ("A2", "LIS"): [
        ("A2-LIS-001", "Transactions, Directions, Announcements & Short Narratives", "Following clear speech in everyday service and travel situations.", [
            "Follow multi-step spoken directions and station/airport announcements.",
            "Identify main topic and key details in short personal stories.",
        ]),
    ],
    ("A2", "SPE"): [
        ("A2-SPE-001", "Describing Past Experiences, Future Plans & Giving Reasons", "Sustaining short multi-turn everyday conversations.", [
            "Describe a past trip or event chronologically with linking words.",
            "Express simple preferences and justify them with 'because/so'.",
        ]),
    ],
    ("A2", "REA"): [
        ("A2-REA-001", "Everyday Emails, Short Narratives & Simple Inference", "Reading connected A2 texts for main ideas and implied practical info.", [
            "Identify main purpose and specific facts in everyday emails and instructions.",
            "Infer basic meaning of unfamiliar words from surrounding context.",
        ]),
    ],
    ("A2", "WRI"): [
        ("A2-WRI-001", "Short Paragraphs, Informal Emails & Editing Common Errors", "Organizing connected sentences with basic cohesive linkers.", [
            "Write an informal email describing a recent event or upcoming plan.",
            "Self-edit tense consistency, articles, and basic punctuation.",
        ]),
    ],
    ("A2", "COM"): [
        ("A2-COM-001", "Invitations, Advice, Polite Requests & Agreeing/Disagreeing", "Navigating common social exchanges smoothly.", [
            "Extend, accept, and politely decline invitations with a brief reason.",
            "Offer constructive advice and express polite disagreement.",
        ]),
    ],
    # B1
    ("B1", "GRA"): [
        ("B1-GRA-001", "Present Perfect Simple vs Present Perfect Continuous", "Contrasting completed results vs ongoing duration with state and activity verbs.", [
            "Form Present Perfect Simple and Present Perfect Continuous accurately across persons.",
            "Contrast result focus (Simple) vs duration/ongoing activity focus (Continuous).",
            "Identify stative verbs that resist continuous aspect and fix common for/since errors.",
        ]),
        ("B1-GRA-002", "Conditionals (2nd), Passive Voice & Reported Speech", "Expanding syntactic range for hypotheticals, processes, and reporting.", [
            "Use the second conditional for unreal present/future situations.",
            "Transform active clauses into appropriate passive structures across common tenses.",
            "Report statements, questions, and requests with appropriate backshift.",
        ]),
    ],
    ("B1", "VOC"): [
        ("B1-VOC-001", "Work, Study, Technology, Collocations & Word Formation", "Building lexical depth through affixes, polysemy, and discourse markers.", [
            "Use accurate verb-noun and adjective-noun collocations in workplace and study contexts.",
            "Derive related word forms (noun/verb/adjective/adverb) using productive affixes.",
        ]),
    ],
    ("B1", "PRO"): [
        ("B1-PRO-001", "Core IPA, Minimal Pairs, Weak Forms, Linking & Rhythm", "Natural connected speech comprehension and clear spoken delivery.", [
            "Recognize and produce weak forms of function words (to, for, of, can, was).",
            "Link consonant-to-vowel boundaries across thought groups naturally.",
        ]),
    ],
    ("B1", "LIS"): [
        ("B1-LIS-001", "Interviews, Talks, Inference & Varied Accents", "Understanding main arguments, details, and speaker attitude at natural speed.", [
            "Distinguish main ideas from supporting examples in interviews and short talks.",
            "Infer speaker attitude from lexical and prosodic cues.",
        ]),
    ],
    ("B1", "SPE"): [
        ("B1-SPE-001", "Justifying Opinions, Work/Travel Situations & Clarification", "Maintaining extended interactive speech and repairing misunderstandings.", [
            "Present and justify an opinion with two clear supporting reasons.",
            "Use clarification and repair strategies smoothly during misunderstandings.",
        ]),
    ],
    ("B1", "REA"): [
        ("B1-REA-001", "Connected Factual Texts, Skimming/Scanning & Cohesion", "Reading workplace and general-interest articles efficiently.", [
            "Skim for gist and scan for specific evidence in multi-paragraph texts.",
            "Track pronoun references and cohesive links across paragraphs.",
        ]),
    ],
    ("B1", "WRI"): [
        ("B1-WRI-001", "Opinion Paragraphs, Formal/Informal Emails & Summaries", "Structured paragraph writing with register awareness and revision.", [
            "Write a coherent opinion paragraph with topic sentence, support, and conclusion.",
            "Adapt greeting, tone, and closing between formal and informal emails.",
        ]),
    ],
    ("B1", "COM"): [
        ("B1-COM-001", "Tactful Opinions, Complaints, Repair & Formality", "Pragmatic appropriateness in social and workplace interactions.", [
            "Soften disagreement and complaints using hedging and polite openers.",
            "Shift register appropriately between colleague, client, and friend.",
        ]),
    ],
    # B2
    ("B2", "GRA"): [
        ("B2-GRA-001", "Third & Mixed Conditionals, Modal Perfect & Inversion", "High-precision syntax for counterfactuals, speculation, and emphasis.", [
            "Construct third and mixed conditionals to link past causes with past/present outcomes.",
            "Use modal perfects (must have, can't have, should have) for past deduction and regret.",
            "Apply negative/restrictive inversion for emphasis in formal contexts.",
        ]),
    ],
    ("B2", "VOC"): [
        ("B2-VOC-001", "Abstract & Professional Lexis, Idioms, Register & Paraphrase", "Precision, connotation awareness, and lexical bundles.", [
            "Select register-appropriate synonyms and avoid repetitive generic words.",
            "Paraphrase complex ideas using accurate collocations and dependent prepositions.",
        ]),
    ],
    ("B2", "PRO"): [
        ("B2-PRO-001", "Assimilation, Elision, Focus Stress & Discourse Intonation", "Intelligibility and persuasive emphasis in extended speech.", [
            "Use contrastive/focus stress to highlight new or corrected information.",
            "Recognize common assimilation and elision patterns in fast natural English.",
        ]),
    ],
    ("B2", "LIS"): [
        ("B2-LIS-001", "Lectures, Debates, Claim-Evidence Structure & Stance", "Synthesizing complex arguments across multiple speakers.", [
            "Separate claims, supporting evidence, and counterexamples in lectures and podcasts.",
            "Identify implicit stance and hedging in multi-speaker discussions.",
        ]),
    ],
    ("B2", "SPE"): [
        ("B2-SPE-001", "Developing Arguments, Negotiation & Structured Presentations", "Sustained fluent argumentation on abstract and professional topics.", [
            "Structure a persuasive mini-presentation with clear signposting.",
            "Negotiate trade-offs and defend a viewpoint against counterarguments.",
        ]),
    ],
    ("B2", "REA"): [
        ("B2-REA-001", "Reports, Argument Analysis, Tone & Comparing Viewpoints", "Critical reading of complex articles and technical texts.", [
            "Distinguish explicit facts from authorial opinion and implication.",
            "Compare and synthesize two contrasting viewpoints on an issue.",
        ]),
    ],
    ("B2", "WRI"): [
        ("B2-WRI-001", "Argumentative Essays, Reports, Proposals & Synthesis", "Cohesive multi-paragraph academic and workplace genres.", [
            "Write a balanced for/against essay or structured workplace proposal.",
            "Use nominalisation, hedging, and advanced linkers appropriately.",
        ]),
    ],
    ("B2", "COM"): [
        ("B2-COM-001", "Persuasion, Diplomacy, Meetings & Implied Meaning", "Managing delicate workplace discussions and indirect meaning.", [
            "Deliver constructive criticism diplomatically without threatening face.",
            "Recognize indirect refusals and hedged disagreement in meetings.",
        ]),
    ],
    # C1
    ("C1", "GRA"): [
        ("C1-GRA-001", "Inverted Conditionals, Cleft Sentences, Nominalisation & Hedging", "Information packaging and stance control in academic/professional prose.", [
            "Use inverted conditionals (Had I known..., Should you need...) in formal discourse.",
            "Package focus cleanly with it-clefts, wh-clefts, and fronting.",
            "Balance nominalisation with readability to maintain formal academic register.",
        ]),
    ],
    ("C1", "VOC"): [
        ("C1-VOC-001", "Academic/Professional Lexis, Semantic Prosody & Connotation", "Discriminating near-synonyms and stance vocabulary with precision.", [
            "Distinguish subtle connotations and semantic prosody among near-synonyms.",
            "Deploy attribution and evidential stance verbs accurately in synthesis.",
        ]),
    ],
    ("C1", "PRO"): [
        ("C1-PRO-001", "Prominence, Nuanced Stance Intonation & Presentation Prosody", "Prosodic control in high-stakes talks and fast connected speech.", [
            "Modulate prominence and pausing to clarify complex multi-clause sentences.",
            "Accommodate unfamiliar accents while monitoring own intelligibility.",
        ]),
    ],
    ("C1", "LIS"): [
        ("C1-LIS-001", "Dense Authentic Speech, Implication & Critical Evaluation", "Tracking fast authentic lectures, meetings, and ironic nuance.", [
            "Extract unstated assumptions and subtle irony from extended authentic audio.",
            "Evaluate the strength and bias of spoken arguments in real time.",
        ]),
    ],
    ("C1", "SPE"): [
        ("C1-SPE-001", "Complex Presentations, Diplomatic Turn-Taking & Reformulation", "Precise spontaneous interaction under challenging questioning.", [
            "Reformulate complex ideas smoothly for non-specialist audiences.",
            "Respond diplomatically and precisely to tough follow-up questions.",
        ]),
    ],
    ("C1", "REA"): [
        ("C1-REA-001", "Long Demanding Texts, Rhetoric, Bias & Implicit Meaning", "Evaluating rhetorical structure, subtext, and ideological framing.", [
            "Analyze how rhetorical structure and word choice shape reader perception.",
            "Identify unstated premises, bias, and limitations in demanding texts.",
        ]),
    ],
    ("C1", "WRI"): [
        ("C1-WRI-001", "Multi-Source Synthesis, Critical Evaluation & Style Control", "Authoritative academic and executive prose with attribution.", [
            "Synthesize multiple sources into a cohesive, critically evaluated argument.",
            "Maintain precise register, thematic progression, and concision across revisions.",
        ]),
    ],
    ("C1", "COM"): [
        ("C1-COM-001", "Face-Saving Diplomacy, Subtext & Cross-Cultural Nuance", "Navigating high-stakes conflict, indirectness, and cross-cultural pragmatics.", [
            "Frame sensitive feedback and conflict resolution to preserve rapport.",
            "Interpret subtext and pragmatic indirectness across cultural contexts.",
        ]),
    ],
    # C2
    ("C2", "GRA"): [
        ("C2-GRA-001", "Stylistic Grammar, Subtle Modality & Marked Word Order", "Intentional syntactic choices for rhetoric, compression, and ambiguity control.", [
            "Manipulate marked word order, ellipsis, and compression for stylistic impact.",
            "Calibrate epistemic and deontic modality to signal exact speaker commitment.",
            "Detect and resolve structural ambiguity during high-level stylistic editing.",
        ]),
    ],
    ("C2", "VOC"): [
        ("C2-VOC-001", "Fine Lexical Distinctions, Rhetoric, Irony & Conceptual Metaphor", "Lexical economy and exact stylistic editing across genres.", [
            "Distinguish rare yet high-value lexical shades in formal and literary contexts.",
            "Recognize and deploy conceptual metaphor, understatement, and lexical economy.",
        ]),
    ],
    ("C2", "PRO"): [
        ("C2-PRO-001", "Rhetorical Rhythm, Subtle Prosody & Irony Intonation", "Nuanced delivery and flexible intelligibility across audiences.", [
            "Use subtle pitch, tempo, and rhythmic contrast to convey irony or emphasis.",
            "Adapt delivery seamlessly between formal rhetoric and rapid spontaneous discourse.",
        ]),
    ],
    ("C2", "LIS"): [
        ("C2-LIS-001", "Nuanced Authentic Input, Allusion & Multi-Speaker Synthesis", "Comprehending layered humour, allusion, and fast overlapping dialogue.", [
            "Decode subtle allusion, understatement, and speaker alignment in authentic media.",
            "Synthesize competing perspectives from dense multi-speaker debates.",
        ]),
    ],
    ("C2", "SPE"): [
        ("C2-SPE-001", "Spontaneous Complex Discourse, Precision & Seamless Style Shifting", "Conveying fine shades of meaning with effortless flexibility.", [
            "Convey subtle reservations, humour, and rhetorical nuance spontaneously.",
            "Shift seamlessly between register levels without losing precision.",
        ]),
    ],
    ("C2", "REA"): [
        ("C2-REA-001", "Ambiguity, Allusion, Intertextuality & Sophisticated Rhetoric", "Interpreting layered meaning across demanding literary and analytical genres.", [
            "Unpack deliberate ambiguity, allusion, and intertextual references.",
            "Synthesize nuanced arguments across divergent specialist sources.",
        ]),
    ],
    ("C2", "WRI"): [
        ("C2-WRI-001", "Genre Mastery, Nuanced Counterargument & Stylistic Editing", "Crafting authoritative, rhythmically controlled prose tailored to audience.", [
            "Anticipate and dismantle sophisticated counterarguments with rhetorical poise.",
            "Edit prose for lexical economy, rhythm, voice, and exact audience fit.",
        ]),
    ],
    ("C2", "COM"): [
        ("C2-COM-001", "Implicature, Layered Irony, Audience Design & Delicate Interaction", "Mastery of relational nuance and high-context communication.", [
            "Interpret and generate conversational implicature and tactful understatement.",
            "Design high-stakes communication for diverse audiences with relational precision.",
        ]),
    ],
}

PREREQUISITE_EDGES = [
    ("PREA1-GRA-001", "PREA1-GRA-002", "Subject pronouns and SVO order precede 'be' statements."),
    ("PREA1-GRA-002", "A1-GRA-001", "Affirmative 'be' foundation precedes full negative/question forms."),
    ("A1-GRA-001", "A1-GRA-002", "Control of 'be' supports Present Continuous formation."),
    ("A1-GRA-002", "A2-GRA-001", "Present tenses precede past and present perfect contrast."),
    ("A2-GRA-001", "B1-GRA-001", "Present Perfect intro precedes Simple vs Continuous contrast."),
    ("B1-GRA-002", "B2-GRA-001", "Second conditional precedes third and mixed conditionals."),
    ("B2-GRA-001", "C1-GRA-001", "Standard inversion and conditionals precede inverted formal conditionals."),
    ("C1-GRA-001", "C2-GRA-001", "Formal information packaging precedes stylistic syntax and ambiguity editing."),
    ("PREA1-VOC-001", "A1-VOC-001", "Survival vocabulary precedes daily routine lexis."),
    ("A1-VOC-001", "A2-VOC-001", "Basic words precede everyday collocations."),
    ("A2-VOC-001", "B1-VOC-001", "Everyday collocations precede work/study word formation."),
    ("B1-VOC-001", "B2-VOC-001", "B1 collocations precede abstract register and paraphrase."),
    ("B2-VOC-001", "C1-VOC-001", "Register awareness precedes semantic prosody and connotation."),
    ("C1-VOC-001", "C2-VOC-001", "Connotation precision precedes literary/rhetorical lexis."),
    ("PREA1-PRO-001", "A1-PRO-001", "Sound awareness precedes vowel contrast and -s/-ed endings."),
    ("A1-PRO-001", "A2-PRO-001", "Word stress precedes IPA reading and schwa."),
    ("A2-PRO-001", "B1-PRO-001", "Schwa and clusters precede weak forms and linking."),
]

# Original, complete, Definition-of-Done-compliant PUBLISHED starter lessons
STARTER_LESSONS = [
    {
        "lesson_code": "PREA1-GRA-001-L01",
        "topic_code": "PREA1-GRA-001",
        "title": "Subject Pronouns & Basic English Word Order (Đại từ chủ ngữ & Trật tự câu cơ bản)",
        "summary": "Học 7 đại từ chủ ngữ tiếng Anh (I, you, he, she, it, we, they) và cấu trúc câu đơn giản Subject + Verb.",
        "language_policy": LessonVersion.LanguagePolicy.VI_FIRST,
        "estimated_minutes": 12,
        "blocks": [
            ("heading", {"text": "1. Trật tự câu cơ bản trong tiếng Anh (Subject + Verb)"}),
            ("paragraph", {
                "text_vi": "Trong tiếng Anh, hầu như mọi câu trần thuật đều cần có **Chủ ngữ (Subject)** đứng trước **Động từ (Verb)**. Khác với tiếng Việt đôi khi có thể lược bỏ chủ ngữ (ví dụ: 'Đang mưa'), tiếng Anh bắt buộc phải có chủ ngữ ('It is raining').",
                "text_en": "In English, declarative sentences normally require an explicit Subject before the Verb.",
            }),
            ("table", {
                "headers": ["Pronoun", "IPA", "Nghĩa tiếng Việt", "Ví dụ"],
                "rows": [
                    ["I", "/aɪ/", "Tôi (luôn viết hoa)", "I study English."],
                    ["you", "/juː/", "Bạn / các bạn", "You speak clearly."],
                    ["he", "/hiː/", "Anh ấy / ông ấy", "He works here."],
                    ["she", "/ʃiː/", "Cô ấy / chị ấy", "She reads daily."],
                    ["it", "/ɪt/", "Nó (vật, sự việc, thời tiết)", "It works well."],
                    ["we", "/wiː/", "Chúng tôi / chúng ta", "We learn together."],
                    ["they", "/ðeɪ/", "Họ / chúng nó", "They live in Hanoi."],
                ],
            }),
            ("example", {"text": "I read every day.", "translation_vi": "Tôi đọc mỗi ngày.", "note": "Chủ ngữ 'I' luôn viết hoa dù đứng ở đâu trong câu."}),
            ("example", {"text": "It is hot today.", "translation_vi": "Hôm nay trời nóng.", "note": "Dùng chủ ngữ giả 'It' cho thời tiết, không bỏ chủ ngữ."}),
            ("example", {"text": "They listen carefully.", "translation_vi": "Họ lắng nghe cẩn thận.", "note": "'They' dùng cho nhiều người hoặc nhiều vật."}),
            ("common_errors", {
                "items": [
                    {"wrong": "i am Minh.", "correct": "I am Minh.", "explanation": "Đại từ 'I' luôn phải viết hoa."},
                    {"wrong": "Is very cold today.", "correct": "It is very cold today.", "explanation": "Tiếng Anh cần chủ ngữ 'It' cho thời tiết."},
                    {"wrong": "My sister she is a nurse.", "correct": "My sister is a nurse.", "explanation": "Không lặp lại chủ ngữ bằng đại từ ngay sau danh từ chủ ngữ."},
                ]
            }),
            ("transfer_task", {
                "prompt": "Viết 3 câu đơn giản giới thiệu bản thân hoặc người thân, mỗi câu bắt đầu bằng một đại từ chủ ngữ khác nhau (I, He/She, We/They).",
                "checklist": ["Có đủ chủ ngữ và động từ", "Viết hoa chữ cái đầu câu và đại từ I", "Kết thúc bằng dấu chấm"],
            }),
        ],
    },
    {
        "lesson_code": "A1-GRA-001-L01",
        "topic_code": "A1-GRA-001",
        "title": "Using 'be' (am / is / are) in Statements, Negatives & Questions",
        "summary": "Nắm chắc động từ 'be' (am/is/are) ở thể khẳng định, phủ định và câu hỏi, đồng thời tránh lỗi bỏ quên 'be' trước tính từ.",
        "language_policy": LessonVersion.LanguagePolicy.VI_FIRST,
        "estimated_minutes": 15,
        "blocks": [
            ("heading", {"text": "1. Khi nào dùng động từ 'be'?"}),
            ("paragraph", {
                "text_vi": "Trong tiếng Việt ta nói 'Tôi bận' hoặc 'Cô ấy là bác sĩ' mà không cần động từ trước tính từ. Trong tiếng Anh, trước tính từ, danh từ nghề nghiệp, hoặc cụm giới từ chỉ nơi chốn **bắt buộc phải có 'be'** (am / is / are).",
                "text_en": "Use am/is/are before adjectives, nouns, and locations. Never omit 'be' before an adjective.",
            }),
            ("table", {
                "headers": ["Subject", "Affirmative", "Negative", "Question"],
                "rows": [
                    ["I", "I am (I'm)", "I am not (I'm not)", "Am I ...?"],
                    ["he / she / it", "She is (She's)", "She is not (isn't)", "Is she ...?"],
                    ["you / we / they", "They are (They're)", "They are not (aren't)", "Are they ...?"],
                ],
            }),
            ("example", {"text": "I am ready for the lesson.", "translation_vi": "Tôi đã sẵn sàng cho bài học.", "note": "'ready' là tính từ nên cần 'am'."}),
            ("example", {"text": "She isn't at home right now.", "translation_vi": "Hiện tại cô ấy không ở nhà.", "note": "Phủ định thêm 'not' sau 'is'."}),
            ("example", {"text": "Are you from Da Nang?", "translation_vi": "Bạn đến từ Đà Nẵng phải không?", "note": "Câu hỏi Yes/No đảo am/is/are lên trước chủ ngữ."}),
            ("common_errors", {
                "items": [
                    {"wrong": "I very tired today.", "correct": "I am very tired today.", "explanation": "Không được bỏ 'am' trước tính từ 'tired'."},
                    {"wrong": "You are a student?", "correct": "Are you a student?", "explanation": "Trong câu hỏi chuẩn, đảo 'Are' lên trước chủ ngữ 'you'."},
                    {"wrong": "He am my brother.", "correct": "He is my brother.", "explanation": "Ngôi thứ 3 số ít (he/she/it) luôn đi với 'is'."},
                ]
            }),
            ("transfer_task", {
                "prompt": "Write 2 affirmative sentences, 1 negative sentence, and 2 questions using am/is/are about yourself and your workplace/home.",
                "checklist": ["Use am, is, and are accurately", "Invert subject and 'be' in questions"],
            }),
        ],
    },
    {
        "lesson_code": "B1-GRA-001-L01",
        "topic_code": "B1-GRA-001",
        "title": "Present Perfect Simple vs Present Perfect Continuous",
        "summary": "Phân biệt rõ trọng tâm kết quả (Present Perfect Simple) và trọng tâm quá trình/thời lượng (Present Perfect Continuous), kèm động từ trạng thái và for/since.",
        "language_policy": LessonVersion.LanguagePolicy.BILINGUAL,
        "estimated_minutes": 20,
        "blocks": [
            ("heading", {"text": "1. Result vs. Ongoing Activity"}),
            ("paragraph", {
                "text_en": "Both tenses connect the past to the present, but they highlight different perspectives: **Present Perfect Simple** (`have/has + V3`) focuses on a completed result, quantity, or state; **Present Perfect Continuous** (`have/has been + V-ing`) focuses on the ongoing activity, duration, or visible side-effect.",
                "text_vi": "Cả hai thì đều nối quá khứ với hiện tại, nhưng Present Perfect Simple nhấn mạnh **kết quả/số lượng đã hoàn thành**, còn Present Perfect Continuous nhấn mạnh **quá trình đang diễn ra, thời lượng hoặc dấu hiệu còn sót lại**.",
            }),
            ("example", {"text": "I have written three reports this morning.", "translation_vi": "Sáng nay tôi đã viết xong ba bản báo cáo.", "note": "Focus on measurable completed quantity (three reports) -> Simple."}),
            ("example", {"text": "I have been writing reports since 8 a.m.", "translation_vi": "Tôi đã ngồi viết báo cáo liên tục từ 8 giờ sáng.", "note": "Focus on continuous activity and duration (since 8 a.m.) -> Continuous."}),
            ("example", {"text": "She has known Minh for five years.", "translation_vi": "Cô ấy đã quen Minh được năm năm.", "note": "'know' is a stative verb -> use Simple, NOT 'has been knowing'."}),
            ("common_errors", {
                "items": [
                    {"wrong": "I have been knowing him since 2020.", "correct": "I have known him since 2020.", "explanation": "Stative verbs (know, believe, own, belong) are normally used in the Simple form."},
                    {"wrong": "I have been reading five books this month.", "correct": "I have read five books this month.", "explanation": "When stating 'how many' completed items, prefer Present Perfect Simple."},
                    {"wrong": "She has worked here since three years.", "correct": "She has worked here for three years.", "explanation": "Use 'for' + duration (three years) and 'since' + starting point (2023)."},
                ]
            }),
            ("transfer_task", {
                "prompt": "Write a short 5-sentence update about your English study or current work project using at least 2 Present Perfect Simple sentences (results/states) and 2 Present Perfect Continuous sentences (ongoing effort/duration).",
                "checklist": ["Correct auxiliary have/has + been + V-ing", "No continuous form with stative verbs", "Accurate for/since usage"],
            }),
        ],
    },
    {
        "lesson_code": "B2-GRA-001-L01",
        "topic_code": "B2-GRA-001",
        "title": "Third & Mixed Conditionals for Counterfactual Reasoning",
        "summary": "Express past counterfactuals and connect past decisions to present outcomes with precision.",
        "language_policy": LessonVersion.LanguagePolicy.BILINGUAL,
        "estimated_minutes": 20,
        "blocks": [
            ("heading", {"text": "1. Linking Past Causes to Past vs. Present Results"}),
            ("paragraph", {
                "text_en": "Use the **Third Conditional** (`If + Past Perfect, would have + V3`) when both the unreal condition and its result belong to the past. Use a **Mixed Conditional** (`If + Past Perfect, would + V-base`) when an unreal past decision affects the present situation.",
                "text_vi": "Dùng câu điều kiện loại 3 khi cả giả định và kết quả đều ở quá khứ; dùng điều kiện hỗn hợp khi quyết định trong quá khứ tạo ra hệ quả ngay ở hiện tại.",
            }),
            ("example", {"text": "If we had backed up the database, we would not have lost yesterday's logs.", "translation_vi": "Nếu chúng ta đã sao lưu cơ sở dữ liệu, chúng ta đã không mất log hôm qua.", "note": "Past condition -> past result (Third Conditional)."}),
            ("example", {"text": "If I had accepted that job in London, I would live there now.", "translation_vi": "Nếu trước đây tôi nhận công việc ở London thì bây giờ tôi đã đang sống ở đó.", "note": "Past condition -> present result (Mixed Conditional)."}),
            ("example", {"text": "Had the team tested the migration earlier, the release would have gone smoothly.", "translation_vi": "Giá như nhóm đã kiểm thử migration sớm hơn, bản phát hành đã diễn ra suôn sẻ.", "note": "Formal inversion omits 'if' and fronts 'Had'."}),
            ("common_errors", {
                "items": [
                    {"wrong": "If I would have known, I would have told you.", "correct": "If I had known, I would have told you.", "explanation": "Never use 'would have' inside the 'if'-clause in standard English."},
                    {"wrong": "If she studied harder last year, she would be in medical school now.", "correct": "If she had studied harder last year, she would be in medical school now.", "explanation": "Unreal past condition requires Past Perfect ('had studied'), not Past Simple."},
                ]
            }),
            ("transfer_task", {
                "prompt": "Write 3 sentences reflecting on a real past decision: one third conditional, one mixed conditional (past -> present), and one formal inverted conditional ('Had I...').",
                "checklist": ["No 'would' in the if-clause", "Tense matches time reference accurately"],
            }),
        ],
    },
]


class Command(BaseCommand):
    help = "Idempotently seeds the 7 CEFR bands, 8 domains, full catalog topics, prerequisites, and starter published lessons."

    @transaction.atomic
    def handle(self, *args, **options):
        bands = {}
        for code, name, seq, desc in BANDS_DATA:
            band, _ = CEFRBand.objects.update_or_create(
                code=code,
                defaults={"name": name, "sequence": seq, "descriptor_summary": desc},
            )
            bands[code] = band

        domains = {}
        for code, name, desc, seq in DOMAINS_DATA:
            domain, _ = Domain.objects.update_or_create(
                code=code,
                defaults={"name": name, "description": desc, "sequence": seq},
            )
            domains[code] = domain

        # Create one structured core module per CEFR band
        modules = {}
        for code, name, seq, desc in BANDS_DATA:
            mod, _ = Module.objects.update_or_create(
                code=f"MOD-{code.upper()}-CORE",
                defaults={
                    "band": bands[code],
                    "title": f"{code} Core Foundation Module",
                    "description": f"Structured multi-domain learning module for {name}.",
                    "sequence": 1,
                    "status": ContentStatus.PUBLISHED if code in {"Pre-A1", "A1", "B1", "B2"} else ContentStatus.PLANNED,
                },
            )
            modules[code] = mod

        topics_by_code: dict[str, Topic] = {}
        module_seq_counter = {code: 1 for code in bands}

        for (band_code, domain_code), items in CATALOG_TOPICS.items():
            band = bands[band_code]
            domain = domains[domain_code]
            comp, _ = Competency.objects.update_or_create(
                code=f"COMP-{band_code.upper()}-{domain_code}",
                defaults={
                    "domain": domain,
                    "level": band,
                    "title": f"{band_code} {domain.name} Core Competency",
                    "description": f"Pedagogical competency cluster for {domain.name} at {band_code}.",
                },
            )
            for topic_code, title, desc, obj_statements in items:
                topic, _ = Topic.objects.get_or_create(
                    code=topic_code,
                    defaults={
                        "primary_domain": domain,
                        "competency": comp,
                        "title": title,
                        "description": desc,
                        "status": ContentStatus.PLANNED,
                    },
                )
                topics_by_code[topic_code] = topic

                TopicLevelMapping.objects.get_or_create(
                    topic=topic,
                    band=band,
                    defaults={
                        "rationale": f"Pedagogically sequenced at {band_code} per English Mastery curriculum blueprint.",
                        "is_primary": True,
                    },
                )
                TopicDomainMapping.objects.get_or_create(topic=topic, domain=domain)
                ModuleTopic.objects.get_or_create(
                    module=modules[band_code],
                    topic=topic,
                    defaults={"sequence": module_seq_counter[band_code]},
                )
                module_seq_counter[band_code] += 1

                for idx, statement in enumerate(obj_statements, start=1):
                    LearningObjective.objects.get_or_create(
                        code=f"{topic_code}-OBJ{idx:02d}",
                        defaults={
                            "topic": topic,
                            "statement": statement,
                            "observable_evidence": f"Demonstrated through guided practice and independent production for {topic_code}.",
                            "sequence": idx,
                        },
                    )

        # Seed acyclic prerequisites
        for src_code, dst_code, rationale in PREREQUISITE_EDGES:
            if src_code in topics_by_code and dst_code in topics_by_code:
                add_prerequisite(topics_by_code[src_code], topics_by_code[dst_code], rationale=rationale)

        # Seed complete, Definition-of-Done-compliant starter PUBLISHED lessons
        now = timezone.now()
        for spec in STARTER_LESSONS:
            topic = topics_by_code[spec["topic_code"]]
            primary_band = topic.level_mappings.filter(is_primary=True).first().band
            lesson, _ = Lesson.objects.get_or_create(
                code=spec["lesson_code"],
                defaults={
                    "topic": topic,
                    "module": modules[primary_band.code],
                    "estimated_minutes": spec["estimated_minutes"],
                    "status": ContentStatus.PUBLISHED,
                },
            )
            version, created = LessonVersion.objects.get_or_create(
                lesson=lesson,
                version_number=1,
                defaults={
                    "title": spec["title"],
                    "summary": spec["summary"],
                    "language_policy": spec["language_policy"],
                    "status": ContentStatus.DRAFT,  # populate blocks before publishing
                    "references": [
                        {
                            "title": "Original English Mastery Curriculum Content",
                            "license": "Original Project Authoring",
                            "note": "Aligned pedagogically with CEFR Companion Volume descriptors.",
                        }
                    ],
                },
            )
            if created:
                for seq, (btype, content) in enumerate(spec["blocks"], start=1):
                    LessonBlock.objects.create(
                        lesson_version=version,
                        block_type=btype,
                        sequence=seq,
                        content=content,
                    )
                for obj in topic.objectives.all()[:6]:
                    LessonObjective.objects.get_or_create(lesson_version=version, objective=obj)
                version.status = ContentStatus.PUBLISHED
                version.published_at = now
                version.save(update_fields=["status", "published_at", "updated_at"])

            if lesson.published_version_id != version.id:
                lesson.published_version = version
                lesson.status = ContentStatus.PUBLISHED
                lesson.save(update_fields=["published_version", "status", "updated_at"])
            if topic.status == ContentStatus.PLANNED:
                topic.status = ContentStatus.PUBLISHED
                topic.save(update_fields=["status", "updated_at"])

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded {CEFRBand.objects.count()} bands, {Domain.objects.count()} domains, "
                f"{Topic.objects.count()} topics, {LearningObjective.objects.count()} objectives, "
                f"{Lesson.objects.filter(published_version__isnull=False).count()} published starter lessons."
            )
        )
