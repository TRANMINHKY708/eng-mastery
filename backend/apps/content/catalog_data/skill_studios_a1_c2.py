"""Original Skill Studio exercises spanning Pre-A1 through C2 across all 6 skill workspaces."""

SKILL_STUDIO_TASKS = [
    # ==================== LISTENING (Pre-A1 -> C2) ====================
    {
        "topic_code": "PREA1-LIS-001", "code": "LIS-PREA1-001", "type": "listening_comprehension",
        "title": "[Pre-A1] Listening: First Day Roll Call & Classroom Numbers",
        "instructions": "Listen without transcript first, note the spelled name and room number, submit, then unlock the transcript.",
        "payload": {
            "level": "Pre-A1", "accent": "International English (Very Slow & Clear)", "duration_seconds": 25,
            "speaker": "Teacher",
            "transcript": "Hello class! Welcome to Room 12. Please open your book to page 4. My name is Ben: B-E-N. Listen and repeat: pen, book, desk.",
            "audio_fallback_note": "Use Play Audio Preview (0.75x or 1.0x) if no studio audio file is uploaded.",
        },
        "questions": [
            ("listening_comprehension", "Which room is the class in?", {"options": [{"id": "a", "label": "Room 4"}, {"id": "b", "label": "Room 12"}, {"id": "c", "label": "Room 20"}]}, {"correct_option": "b"}, 1.0, "The teacher welcomes the class to Room 12.", "R"),
            ("listening_comprehension", "Which page should students open?", {"options": [{"id": "a", "label": "Page 4"}, {"id": "b", "label": "Page 12"}, {"id": "c", "label": "Page 14"}]}, {"correct_option": "a"}, 1.0, "The teacher says: 'Please open your book to page 4.'", "R"),
        ],
    },
    {
        "topic_code": "A2-LIS-001", "code": "LIS-A2-001", "type": "listening_comprehension",
        "title": "[A2] Listening: Train Station Platform Change & Directions",
        "instructions": "Listen for the updated platform and departure time before revealing the transcript.",
        "payload": {
            "level": "A2", "accent": "British / International English", "duration_seconds": 35,
            "speaker": "Station Announcer",
            "transcript": "Good afternoon passengers. The 2:15 express train to Da Nang normally departs from Platform 3, but due to maintenance today it will leave from Platform 6 at 2:25. Turn right after the ticket barrier and follow the green signs.",
            "audio_fallback_note": "Browser speech synthesis preview available.",
        },
        "questions": [
            ("listening_comprehension", "Which platform does the train depart from today?", {"options": [{"id": "a", "label": "Platform 3"}, {"id": "b", "label": "Platform 6"}, {"id": "c", "label": "Platform 2"}]}, {"correct_option": "b"}, 1.0, "Due to maintenance, today it leaves from Platform 6.", "U"),
            ("listening_comprehension", "What is the updated departure time?", {"options": [{"id": "a", "label": "2:15"}, {"id": "b", "label": "2:25"}, {"id": "c", "label": "3:00"}]}, {"correct_option": "b"}, 1.0, "The train is delayed 10 minutes to 2:25.", "R"),
        ],
    },
    {
        "topic_code": "B1-LIS-001", "code": "LIS-B1-001", "type": "listening_comprehension",
        "title": "[B1] Listening: Podcast Interview on Hybrid Work Habits",
        "instructions": "Identify the speaker's main point and attitude before unlocking the transcript.",
        "payload": {
            "level": "B1", "accent": "American / International English", "duration_seconds": 45,
            "speaker": "Product Designer (Interview)",
            "transcript": "To be honest, switching to three days at home and two days in the office took a month to get used to. At first I missed quick desk chats, yet having quiet mornings at home lets me finish deep design work twice as fast. For instance, last week I completed an entire prototype before lunch on Tuesday.",
            "audio_fallback_note": "Browser speech synthesis preview available.",
        },
        "questions": [
            ("listening_comprehension", "How does the speaker feel overall about hybrid work now?", {"options": [{"id": "a", "label": "Completely negative"}, {"id": "b", "label": "Balanced but overall positive due to deep focus time"}, {"id": "c", "label": "Wants five days in the office"}]}, {"correct_option": "b"}, 1.0, "Despite missing quick desk chats initially, she values finishing deep work twice as fast.", "U"),
        ],
    },
    {
        "topic_code": "B2-LIS-001", "code": "LIS-B2-001", "type": "listening_comprehension",
        "title": "[B2] Listening: Mini-Lecture on Automation & Human Oversight",
        "instructions": "Separate the speaker's concession from their core thesis.",
        "payload": {
            "level": "B2", "accent": "International Academic English", "duration_seconds": 50,
            "speaker": "Systems Researcher",
            "transcript": "Granted, automated checklists catch repetitive compliance errors faster than any human reviewer. Even so, teams that treat automation as a complete substitute for domain judgment quickly run into brittle edge cases. Our three-year audit across twelve engineering groups found that hybrid review workflows reduced severe incidents by nearly forty percent.",
            "audio_fallback_note": "Browser speech synthesis preview available.",
        },
        "questions": [
            ("listening_comprehension", "What is the researcher's central conclusion?", {"options": [{"id": "a", "label": "Automation should replace human reviewers entirely."}, {"id": "b", "label": "Combining automated checks with human domain judgment reduces severe incidents most effectively."}, {"id": "c", "label": "Checklists cause compliance errors."}]}, {"correct_option": "b"}, 1.0, "The concession ('Granted...') acknowledges speed, while the thesis highlights hybrid workflows.", "U"),
        ],
    },
    {
        "topic_code": "C1-LIS-001", "code": "LIS-C1-001", "type": "listening_comprehension",
        "title": "[C1] Listening: Policy Briefing — Detecting Selection Bias & Subtext",
        "instructions": "Listen critically for unstated methodological limitations.",
        "payload": {
            "level": "C1", "accent": "International Executive English", "duration_seconds": 55,
            "speaker": "Policy Analyst",
            "transcript": "The vendor's headline figure sounds impressive: ninety-two percent of users who completed all twelve modules reported higher workplace confidence. What the press release quietly omits, however, is that fewer than one in five enrollees ever reached module six. Drawing universal efficacy claims from such a self-selected cohort stretches the evidence considerably.",
            "audio_fallback_note": "Browser speech synthesis preview available.",
        },
        "questions": [
            ("listening_comprehension", "Why does the analyst question the vendor's 92% satisfaction claim?", {"options": [{"id": "a", "label": "The survey was never conducted."}, {"id": "b", "label": "High dropout means only a small self-selected minority completed all modules (survivorship bias)."}, {"id": "c", "label": "Confidence cannot be asked in surveys."}]}, {"correct_option": "b"}, 1.0, "Fewer than 20% reached module 6, creating severe survivorship/selection bias.", "U"),
        ],
    },
    {
        "topic_code": "C2-LIS-001", "code": "LIS-C2-001", "type": "listening_comprehension",
        "title": "[C2] Listening: Panel Debate — Allusion, Litotes & Convergence",
        "instructions": "Decode understatement, allusion, and speaker convergence.",
        "payload": {
            "level": "C2", "accent": "International Panel English", "duration_seconds": 55,
            "speaker": "Economics Commentator",
            "transcript": "My colleague's diagnosis of short-term margin pressure is not altogether implausible. Where we part company is the remedy: slashing R&D to hit a single quarterly target would be a textbook Pyrrhic victory—buying applause in April while forfeiting competitiveness by autumn.",
            "audio_fallback_note": "Browser speech synthesis preview available.",
        },
        "questions": [
            ("listening_comprehension", "How does the commentator position themselves relative to their colleague?", {"options": [{"id": "a", "label": "Total disagreement on both diagnosis and remedy"}, {"id": "b", "label": "Partial, understated agreement on the diagnosis, but sharp rejection of the proposed remedy"}, {"id": "c", "label": "Full endorsement of slashing R&D"}]}, {"correct_option": "b"}, 1.0, "'not altogether implausible' (litotes) grants partial credit to the diagnosis, while 'Pyrrhic victory' rejects cutting R&D.", "U"),
        ],
    },

    # ==================== READING (Pre-A1 -> C2) ====================
    {
        "topic_code": "PREA1-REA-001", "code": "REA-PREA1-001", "type": "reading_comprehension",
        "title": "[Pre-A1] Reading: Community Library Door Sign",
        "instructions": "Read the short sign and answer explicit questions.",
        "payload": {
            "level": "Pre-A1", "genre": "Public Sign",
            "passage": "GREEN PARK LIBRARY — OPEN: Monday to Saturday, 8:00 a.m. – 6:00 p.m. CLOSED: Sunday. PLEASE BE QUIET. NO FOOD OR DRINKS INSIDE.",
            "annotations": [{"term": "quiet", "gloss_vi": "yên lặng"}, {"term": "inside", "gloss_vi": "bên trong"}],
        },
        "questions": [
            ("reading_comprehension", "Is the library open on Sunday?", {"options": [{"id": "a", "label": "Yes"}, {"id": "b", "label": "No"}]}, {"correct_option": "b"}, 1.0, "The sign clearly reads 'CLOSED: Sunday'.", "R"),
        ],
    },
    {
        "topic_code": "A1-REA-001", "code": "REA-A1-001", "type": "reading_comprehension",
        "title": "[A1] Reading: Short Message About Saturday Study Group",
        "instructions": "Locate explicit time, location, and items to bring.",
        "payload": {
            "level": "A1", "genre": "Short Message",
            "passage": "Hi everyone! Our A1 English study group meets this Saturday at 9:30 a.m. at Lotus Coffee on Tran Phu Street. Please bring a notebook and two questions about Present Simple. See you there! — Minh",
            "annotations": [{"term": "study group", "gloss_vi": "nhóm học tập"}, {"term": "bring", "gloss_vi": "mang theo"}],
        },
        "questions": [
            ("reading_comprehension", "What time does the study group meet?", {"options": [{"id": "a", "label": "9:00 a.m."}, {"id": "b", "label": "9:30 a.m."}, {"id": "c", "label": "2:30 p.m."}]}, {"correct_option": "b"}, 1.0, "The message states Saturday at 9:30 a.m.", "R"),
        ],
    },
    {
        "topic_code": "A2-REA-001", "code": "REA-A2-001", "type": "reading_comprehension",
        "title": "[A2] Reading: Email Rescheduling a Workshop",
        "instructions": "Read the email and infer meaning from context.",
        "payload": {
            "level": "A2", "genre": "Everyday Email",
            "passage": "Subject: New Date for Pronunciation Workshop. Dear Learners, Because the community center is repairing its air conditioning this Thursday, we have moved our workshop to Saturday at 10:00 a.m. Your registration is still valid, so you do not need to sign up again. If you cannot attend on Saturday, reply to this email for a full refund.",
            "annotations": [{"term": "valid", "gloss_vi": "còn hiệu lực"}, {"term": "full refund", "gloss_vi": "hoàn tiền đầy đủ"}],
        },
        "questions": [
            ("reading_comprehension", "Do already registered learners need to register again?", {"options": [{"id": "a", "label": "Yes, before Friday."}, {"id": "b", "label": "No, their registration is still valid."}]}, {"correct_option": "b"}, 1.0, "'Your registration is still valid, so you do not need to sign up again.'", "R"),
        ],
    },
    {
        "topic_code": "B2-REA-001", "code": "REA-B2-001", "type": "reading_comprehension",
        "title": "[B2] Reading: Comparing Two Viewpoints on Four-Day Workweeks",
        "instructions": "Distinguish evidence, limitations, and authorial stance.",
        "payload": {
            "level": "B2", "genre": "Analytical Report",
            "passage": "Proponents of the four-day workweek cite pilot programs in which output remained steady while employee burnout fell sharply. Critics counter that these trials disproportionately featured knowledge-sector firms with flexible schedules, leaving open whether hospitals, logistics hubs, or retail teams could replicate similar gains without expanding payroll costs. A balanced evaluation therefore treats shorter weeks not as a universal mandate, but as a context-dependent design choice.",
            "annotations": [{"term": "disproportionately", "gloss_vi": "không cân xứng / thiên lệch tỷ trọng"}, {"term": "universal mandate", "gloss_vi": "quy định áp dụng đồng loạt cho mọi nơi"}],
        },
        "questions": [
            ("reading_comprehension", "What key reservation do critics raise about four-day workweek pilots?", {"options": [{"id": "a", "label": "Employee burnout increased in every pilot."}, {"id": "b", "label": "Most pilots focused on flexible knowledge-sector firms and may not generalize cleanly to shift-based sectors."}, {"id": "c", "label": "Output dropped to zero."}]}, {"correct_option": "b"}, 1.0, "Sentence 2 notes pilots disproportionately featured flexible knowledge-sector firms.", "U"),
        ],
    },
    {
        "topic_code": "C1-REA-001", "code": "REA-C1-001", "type": "reading_comprehension",
        "title": "[C1] Reading: Rhetorical Framing in Metrics-Driven Education",
        "instructions": "Analyze lexical framing and implied critique.",
        "payload": {
            "level": "C1", "genre": "Critical Essay",
            "passage": "When educational platforms reduce language growth to a single 'fluency percentage' or an unbroken daily streak, they borrow the grammar of slot-machine engagement rather than cognitive science. Goodhart's Law quickly follows: once a proxy metric becomes the target, learners optimize for streak preservation—tapping through trivial recognition drills—rather than enduring the productive friction of unscripted speaking or revision.",
            "annotations": [{"term": "proxy metric", "gloss_vi": "chỉ số đại diện gián tiếp"}, {"term": "productive friction", "gloss_vi": "độ khó mang tính xây dựng giúp não học sâu"}],
        },
        "questions": [
            ("reading_comprehension", "Why does the author invoke Goodhart's Law?", {"options": [{"id": "a", "label": "To argue that all measurement is useless."}, {"id": "b", "label": "To explain how optimizing for shallow streak/percentage targets can displace genuine deep practice."}, {"id": "c", "label": "To recommend longer daily streaks."}]}, {"correct_option": "b"}, 1.0, "When proxy metrics become targets, learners game easy drills instead of tackling harder productive tasks.", "U"),
        ],
    },
    {
        "topic_code": "C2-REA-001", "code": "REA-C2-001", "type": "reading_comprehension",
        "title": "[C2] Reading: Structural Irony & Intertextuality in Innovation Rhetoric",
        "instructions": "Analyze voice, irony, and subtle reframing.",
        "payload": {
            "level": "C2", "genre": "Editorial Commentary",
            "passage": "Every decade anoints a fresh vocabulary of inevitability. Yesterday's 'disruptive synergy' returns today dressed in sleeker algorithmic plumage, promising frictionless mastery without the indignity of effort. Yet language—stubbornly social, recursive, and alive—refuses to behave like a software patch. One does not install nuance; one inhabits it, mistake by unglamorous mistake.",
            "annotations": [{"term": "anoints", "gloss_vi": "tôn phong (hàm ý châm biếm nhẹ)"}, {"term": "plumage", "gloss_vi": "bộ lông hào nhoáng bề ngoài"}],
        },
        "questions": [
            ("reading_comprehension", "What is the rhetorical effect of comparing language acquisition to 'a software patch'?", {"options": [{"id": "a", "label": "To praise instant installation of vocabulary."}, {"id": "b", "label": "To critique techno-utopian claims that complex social mastery can be downloaded effortlessly."}, {"id": "c", "label": "To explain software engineering."}]}, {"correct_option": "b"}, 1.0, "The contrast ('refuses to behave like a software patch... one inhabits it, mistake by unglamorous mistake') satirizes effortless-mastery hype.", "U"),
        ],
    },

    # ==================== WRITING (Pre-A1 -> C2) ====================
    {
        "topic_code": "A1-WRI-001", "code": "WRI-A1-001", "type": "writing_response", "rubric_code": "RUBRIC-WRITING-CORE",
        "title": "[A1] Writing: Personal Profile & Daily Routine (50–80 words)",
        "instructions": "Write 5–7 simple sentences introducing yourself, your city, and your weekday routine using Present Simple and 'and/but/because'.",
        "payload": {"level": "A1", "genre": "Personal Note", "audience": "Classmates", "min_words": 45, "max_words": 90},
        "questions": [],
    },
    {
        "topic_code": "A2-WRI-001", "code": "WRI-A2-001", "type": "writing_response", "rubric_code": "RUBRIC-WRITING-CORE",
        "title": "[A2] Writing: Informal Email About a Recent Trip (80–120 words)",
        "instructions": "Write a friendly email to a friend describing a recent weekend outing (Past Simple) and inviting them to join your next plan.",
        "payload": {"level": "A2", "genre": "Informal Email", "audience": "Close Friend", "min_words": 75, "max_words": 130},
        "questions": [],
    },
    {
        "topic_code": "B2-WRI-001", "code": "WRI-B2-001", "type": "writing_response", "rubric_code": "RUBRIC-WRITING-CORE",
        "title": "[B2] Writing: Balanced For/Against Essay — Remote vs. On-Site Teams (180–240 words)",
        "instructions": "Present arguments for both arrangements using academic hedging, clear paragraphing, and a reasoned conclusion.",
        "payload": {"level": "B2", "genre": "Argumentative Essay", "audience": "General Professional Readership", "min_words": 170, "max_words": 260},
        "questions": [],
    },
    {
        "topic_code": "C1-WRI-001", "code": "WRI-C1-001", "type": "writing_response", "rubric_code": "RUBRIC-WRITING-CORE",
        "title": "[C1] Writing: Executive Proposal — Evidence-Based Training Reform (220–280 words)",
        "instructions": "Synthesize competing priorities (cost, measurable retention, employee autonomy) into a concise formal proposal.",
        "payload": {"level": "C1", "genre": "Formal Executive Proposal", "audience": "Leadership Committee", "min_words": 210, "max_words": 300},
        "questions": [],
    },
    {
        "topic_code": "C2-WRI-001", "code": "WRI-C2-001", "type": "writing_response", "rubric_code": "RUBRIC-WRITING-CORE",
        "title": "[C2] Writing: Editorial Essay — Steelmanning & Stylistic Precision (250–320 words)",
        "instructions": "Write a nuanced editorial on whether machine translation diminishes or deepens the value of human foreign-language mastery. Steelman the opposing view and refine sentence cadence across revisions.",
        "payload": {"level": "C2", "genre": "Opinion Editorial", "audience": "Educated International Readership", "min_words": 240, "max_words": 350},
        "questions": [],
    },

    # ==================== SPEAKING (A1 -> C2) ====================
    {
        "topic_code": "A1-SPE-001", "code": "SPE-A1-001", "type": "speaking_response", "rubric_code": "RUBRIC-SPEAKING-CORE",
        "title": "[A1] Speaking: 30-Second Self-Introduction",
        "instructions": "Introduce your name, city, job/study, and two hobbies clearly.",
        "payload": {"level": "A1", "recommended_seconds": 30, "guiding_points": ["What is your name and where do you live?", "What do you do?", "What do you enjoy in your free time?"]},
        "questions": [],
    },
    {
        "topic_code": "A2-SPE-001", "code": "SPE-A2-001", "type": "speaking_response", "rubric_code": "RUBRIC-SPEAKING-CORE",
        "title": "[A2] Speaking: Describe a Memorable Trip or Weekend",
        "instructions": "Speak for 45–60 seconds narrating a past experience in chronological order and explaining why you enjoyed it.",
        "payload": {"level": "A2", "recommended_seconds": 50, "guiding_points": ["When and where did you go?", "What did you do first and next?", "Why was it memorable?"]},
        "questions": [],
    },
    {
        "topic_code": "B2-SPE-001", "code": "SPE-B2-001", "type": "speaking_response", "rubric_code": "RUBRIC-SPEAKING-CORE",
        "title": "[B2] Speaking: 90-Second Signposted Proposal & Trade-Off Defense",
        "instructions": "Propose one concrete improvement to your workplace or study system, signpost two benefits, and address one likely objection.",
        "payload": {"level": "B2", "recommended_seconds": 90, "guiding_points": ["State the problem concisely", "Signpost 2 clear benefits", "Pre-empt 1 realistic objection"]},
        "questions": [],
    },
    {
        "topic_code": "C1-SPE-001", "code": "SPE-C1-001", "type": "speaking_response", "rubric_code": "RUBRIC-SPEAKING-CORE",
        "title": "[C1] Speaking: Executive Reformulation for a Non-Specialist Audience",
        "instructions": "Explain a complex concept from your profession or field in 90–120 seconds without opaque jargon, then anticipate one skeptical follow-up.",
        "payload": {"level": "C1", "recommended_seconds": 100, "guiding_points": ["Use one clear everyday analogy", "Clarify what the concept does NOT mean", "Close with practical impact"]},
        "questions": [],
    },
    {
        "topic_code": "C2-SPE-001", "code": "SPE-C2-001", "type": "speaking_response", "rubric_code": "RUBRIC-SPEAKING-CORE",
        "title": "[C2] Speaking: Spontaneous Nuanced Monologue — Speed vs. Craft",
        "instructions": "Speak for 2 minutes weighing short-term velocity against long-term craftsmanship, shifting smoothly between analytical framing and vivid example.",
        "payload": {"level": "C2", "recommended_seconds": 120, "guiding_points": ["Define boundary conditions where each priority wins", "Include measured understatement or irony if natural", "Conclude memorably"]},
        "questions": [],
    },

    # ==================== PRONUNCIATION (A2 -> C2) ====================
    {
        "topic_code": "A2-PRO-001", "code": "PRO-A2-001", "type": "pronunciation_recording", "rubric_code": "RUBRIC-SPEAKING-CORE",
        "title": "[A2] Pronunciation: Schwa /ə/ & Two-Syllable Stress Pairs",
        "instructions": "Listen to stress contrast and relaxed unstressed vowels, then practice aloud.",
        "payload": {
            "level": "A2", "target_contrast": "Word Stress & Schwa /ə/",
            "minimal_pairs": [
                {"word_a": "PREsent (n)", "ipa_a": "/ˈprez.ənt/", "word_b": "preSENT (v)", "ipa_b": "/prɪˈzent/"},
                {"word_a": "REcord (n)", "ipa_a": "/ˈrek.ɔːd/", "word_b": "reCORD (v)", "ipa_b": "/rɪˈkɔːd/"},
                {"word_a": "aBOUT", "ipa_a": "/əˈbaʊt/", "word_b": "baNAna", "ipa_b": "/bəˈnɑː.nə/"},
            ],
            "sentence_drill": "We will record a new record and present a small present today.",
            "intelligibility_note": "Clear stress placement boosts intelligibility across every English variety.",
        },
        "questions": [],
    },
    {
        "topic_code": "B1-PRO-001", "code": "PRO-B1-001", "type": "pronunciation_recording", "rubric_code": "RUBRIC-SPEAKING-CORE",
        "title": "[B1] Pronunciation: Weak Forms & Consonant-to-Vowel Linking",
        "instructions": "Practice smooth linking across word boundaries without stressing unstressed function words.",
        "payload": {
            "level": "B1", "target_contrast": "Weak Forms & C-V Linking",
            "minimal_pairs": [
                {"word_a": "can (weak)", "ipa_a": "/kən/", "word_b": "can't (strong)", "ipa_b": "/kænt / kɑːnt/"},
                {"word_a": "pick it up", "ipa_a": "/pɪk ɪt ʌp/", "word_b": "check it out", "ipa_b": "/tʃek ɪt aʊt/"},
            ],
            "sentence_drill": "I can pick it up for you at a quarter to eight.",
            "intelligibility_note": "Keep 'can' light and fast while holding a full clear vowel in 'can't'.",
        },
        "questions": [],
    },
    {
        "topic_code": "B2-PRO-001", "code": "PRO-B2-001", "type": "pronunciation_recording", "rubric_code": "RUBRIC-SPEAKING-CORE",
        "title": "[B2–C2] Pronunciation: Contrastive Focus Stress & Fall-Rise Nuance",
        "instructions": "Practice moving tonic prominence to change pragmatic meaning.",
        "payload": {
            "level": "B2", "target_contrast": "Contrastive Stress & Fall-Rise",
            "minimal_pairs": [
                {"word_a": "WE need to test it", "ipa_a": "(not another team)", "word_b": "We need to TEST it", "ipa_b": "(not merely debate it)"},
                {"word_a": "It's clean. (↘)", "ipa_a": "(full praise)", "word_b": "It's clean... (↘↗)", "ipa_b": "(polite reservation)"},
            ],
            "sentence_drill": "I didn't say we should cancel the launch—I said we should verify the backup first.",
            "intelligibility_note": "No fake transcript-only phonetic score is generated; listen critically to your own pitch contour.",
        },
        "questions": [],
    },

    # ==================== COMMUNICATION & PRAGMATICS (A1 -> C2) ====================
    {
        "topic_code": "A1-COM-001", "code": "COM-A1-001", "type": "role_play", "rubric_code": "RUBRIC-PRAGMATICS-CORE",
        "title": "[A1] Communication: Polite Request & Clarification at a Café",
        "instructions": "Order a drink politely and ask the barista to repeat the total price.",
        "payload": {
            "level": "A1", "context": "You are ordering iced coffee at a busy café and didn't catch the price clearly.",
            "relationship": "Customer & Service Staff", "register": "Polite Everyday",
            "goal": "Order politely with 'please' and ask for repetition kindly.",
            "alternative_expressions": [
                {"register": "Polite & Natural", "phrase": "Hi, could I have one iced coffee, please? Sorry, could you repeat the total?"},
                {"register": "Too Abrupt (Avoid)", "phrase": "Give me coffee. Say price again."},
            ],
        },
        "questions": [],
    },
    {
        "topic_code": "B2-COM-001", "code": "COM-B2-001", "type": "role_play", "rubric_code": "RUBRIC-PRAGMATICS-CORE",
        "title": "[B2] Communication: Delivering Diplomatic Feedback on a Client Deck",
        "instructions": "Tell a colleague their presentation deck has too much dense text before tomorrow's client pitch without discouraging them.",
        "payload": {
            "level": "B2", "context": "Your colleague spent hours building a 25-slide deck, but slides 8–14 are walls of text that executives will skim past.",
            "relationship": "Close Peer Colleague", "register": "Collaborative & Constructive",
            "goal": "Praise strong data research while suggesting tighter visual takeaways.",
            "alternative_expressions": [
                {"register": "Constructive & Face-Saving", "phrase": "The data research in Slides 8–14 is really thorough. To make sure executives catch your key point in 10 seconds, what if we pull the main takeaway into the headline and move the full tables to the appendix?"},
                {"register": "Too Blunt (Avoid)", "phrase": "Slides 8 to 14 are unreadable walls of text. Redo them."},
            ],
        },
        "questions": [],
    },
    {
        "topic_code": "C1-COM-001", "code": "COM-C1-001", "type": "role_play", "rubric_code": "RUBRIC-PRAGMATICS-CORE",
        "title": "[C1] Communication: Resolving Cross-Team Ownership Friction",
        "instructions": "Intervene calmly when two teams blame each other for a delayed integration handoff.",
        "payload": {
            "level": "C1", "context": "In a tense weekly sync, Frontend and Backend leads are trading blame over an undocumented API field change.",
            "relationship": "Cross-functional Lead / Facilitator", "register": "Diplomatic, Decisive, Blameless",
            "goal": "De-escalate blame and lock in a concrete contract verification step.",
            "alternative_expressions": [
                {"register": "High-Trust De-escalation", "phrase": "Clearly both teams were pushing hard to ship on schedule, and our handoff check left a gap. Rather than litigating yesterday's change, let's agree on a shared OpenAPI diff check before every merge starting today."},
                {"register": "Avoid (Evasive)", "phrase": "Let's not worry about API contracts, it'll work out next time."},
            ],
        },
        "questions": [],
    },
    {
        "topic_code": "C2-COM-001", "code": "COM-C2-001", "type": "role_play", "rubric_code": "RUBRIC-PRAGMATICS-CORE",
        "title": "[C2] Communication: Declining an Unrealistic Executive Deadline With Relational Precision",
        "instructions": "Push back on a senior VP's sudden request to ship an unverified security feature by Friday while strengthening strategic trust.",
        "payload": {
            "level": "C2", "context": "A senior VP asks in a multi-stakeholder call if you can squeeze an unaudited payment integration into Friday's release to impress a prospect.",
            "relationship": "Senior Engineer / Product Lead speaking to Executive + Account Team", "register": "Authoritative, Empathetic, Multi-Audience",
            "goal": "Protect security integrity, avoid embarrassing the VP publicly, and offer a credible prospect-ready alternative.",
            "alternative_expressions": [
                {"register": "C2 Multi-Audience Precision", "phrase": "I share the urgency to give this prospect total confidence on Friday. Because an unaudited payment rollout could expose both us and the client to avoidable liability, I'd rather not overpromise production access this week—instead, we can demo the full flow in staging on Friday and ship production cleanly next Wednesday right after security sign-off."},
                {"register": "Avoid (Public Confrontation)", "phrase": "That's reckless and completely out of the question."},
            ],
        },
        "questions": [],
    },
]
