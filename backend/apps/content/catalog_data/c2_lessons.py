"""Original C2 lessons (8 topics across all 8 domains). Language policy: en_first."""

C2_LESSONS = [
    {
        "lesson_code": "C2-GRA-001-L01",
        "topic_code": "C2-GRA-001",
        "title": "Stylistic Syntax, Subtle Modality, Ellipsis & Ambiguity Control",
        "summary": "Deploy marked word order, authentic ellipsis, calibrated epistemic modality, and surgical editing to resolve structural ambiguity.",
        "language_policy": "en_first",
        "estimated_minutes": 24,
        "blocks": [
            ("heading", {"text": "1. Grammar as Rhetorical Instrument & Precision Editing"}),
            ("paragraph", {
                "text_en": "At C2, grammar moves beyond rule compliance into **stylistic intent**. Marked fronting (*Brilliant though the draft may be, its premise falters*), crisp verbal ellipsis (*She promised to revise the appendix, and revise it she did*), calibrated epistemic modality (*might well have been*, *can scarcely be overstated*), and elimination of **dangling modifiers / syntactic ambiguity** distinguish authoritative prose.",
                "text_vi": "Ghi chú: Ở C2, ngữ pháp là công cụ điều khiển nhịp điệu tu từ, mức độ cam kết của người nói và loại trừ triệt để sự mơ hồ cấu trúc.",
            }),
            ("example", {"text": "Compelling though the metric may appear, it masks widening attrition among novice users.", "translation_vi": "Dù chỉ số trông rất thuyết phục, nó lại che giấu tỷ lệ rời bỏ gia tăng ở người mới.", "note": "Concessive adjective fronting ('Adj + though + S + V')."}),
            ("example", {"text": "Ambiguous: 'Visiting reviewers can be exhausting.' → Disambiguated: 'Hosting visiting reviewers can be exhausting.' / 'Reviewers who visit on-site often feel exhausted.'", "translation_vi": "Nhận diện và khử câu mơ hồ cấu trúc trong biên tập chuyên nghiệp.", "note": "Ambiguity management."}),
            ("example", {"text": "He might well have reconsidered, had the caveat been stated upfront.", "translation_vi": "'might well have' biểu thị khả năng rất đáng kể trong quá khứ giả định.", "note": "Subtle epistemic modality."}),
            ("common_errors", {"items": [
                {"wrong": "Dangling modifier: 'Having audited the logs, the bug became obvious immediately.'", "correct": "Having audited the logs, the engineers spotted the bug immediately.", "explanation": "The implied subject of 'Having audited' must match the main-clause subject ('the engineers', not 'the bug')."},
            ]}),
            ("transfer_task", {"prompt": "Edit three sentences of your own writing to eliminate any dangling modifiers, introduce one concessive fronting ('... though it may be'), and calibrate modality precisely."}),
        ],
        "exercises": [
            {
                "code": "C2-GRA-001-EX01",
                "type": "single_choice",
                "title": "Practice: Dangling Modifiers & Marked Syntax",
                "instructions": "Identify syntactically unambiguous and stylistically accurate C2 sentences.",
                "questions": [
                    ("single_choice", "Which sentence is free of a dangling participle modifier?", {"options": [{"id": "a", "label": "Walking through the archive, the missing ledger caught my eye."}, {"id": "b", "label": "Walking through the archive, I spotted the missing ledger."}, {"id": "c", "label": "Having finished the review, the document was published."}]}, {"correct_option": "b"}, 1.0, "In (b), 'I' is the agent performing 'Walking'; in (a) and (c), inanimate subjects dangle illogically.", "U"),
                    ("single_choice", "Complete the formal concessive fronting: '___ though the timeline appears, the team has delivered tighter releases.'", {"options": [{"id": "a", "label": "Daunting"}, {"id": "b", "label": "Despite daunting"}, {"id": "c", "label": "Although daunting"}]}, {"correct_option": "a"}, 1.0, "Fronted adjective + 'though' ('Daunting though...') carries the concessive force without 'although/despite'.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "C2-VOC-001-L01",
        "topic_code": "C2-VOC-001",
        "title": "Fine Lexical Distinctions, Conceptual Metaphor & Lexical Economy",
        "summary": "Master subtle near-synonym distinctions, coherent conceptual metaphors, and razor-sharp lexical economy.",
        "language_policy": "en_first",
        "estimated_minutes": 22,
        "blocks": [
            ("heading", {"text": "1. Precision Without Pretension: Exact Word Choice & Metaphor Coherence"}),
            ("paragraph", {
                "text_en": "True C2 vocabulary is NOT obscure thesaurus stuffing; it is **choosing the single mot juste** that carries the exact semantic, pragmatic, and rhythmic weight required — distinguishing *disinterested* (impartial) from *uninterested* (bored), *precipitate* (hasty) from *precipitous* (steep), and avoiding **mixed metaphors** that clash visually.",
                "text_vi": "Từ vựng C2 không phải dùng từ hiếm để khoe chữ, mà là chọn đúng từ duy nhất mang chính xác sắc thái và tránh trộn ẩn dụ khập khiễng.",
            }),
            ("example", {"text": "A judge must remain **disinterested** (impartial), never **uninterested** (indifferent).", "translation_vi": "Phân biệt cặp từ hay bị nhầm ngay cả ở trình độ cao.", "note": "Precision distinction."}),
            ("example", {"text": "Mixed metaphor (avoid): 'We must nip this bottleneck in the bud before it snowballs off the rails.' → Coherent: 'We must clear this bottleneck before throughput stalls.'", "translation_vi": "Giữ nhất quán trường ẩn dụ xuyên suốt câu.", "note": "Metaphorical coherence."}),
            ("example", {"text": "Lexical economy: 'speak in a way that intentionally leaves two interpretations open' → **equivocate**.", "translation_vi": "Một động từ chính xác thay thế cả mệnh đề diễn giải dài.", "note": "Economy with clarity."}),
            ("common_errors", {"items": [
                {"wrong": "Confusing 'complimentary' (free/praising) with 'complementary' (mutually enhancing)", "correct": "Two skills are 'complementary'; hotel breakfast is 'complimentary'", "explanation": "Classic high-level lexical trap."},
            ]}),
            ("transfer_task", {"prompt": "Write 3 concise sentences demonstrating accurate distinctions between (1) disinterested/uninterested, (2) complementary/complimentary, and (3) a coherent sustained metaphor."}),
        ],
        "exercises": [
            {
                "code": "C2-VOC-001-EX01",
                "type": "single_choice",
                "title": "Practice: Fine C2 Lexical Distinctions",
                "instructions": "Select the exact word required by meaning.",
                "questions": [
                    ("single_choice", "An arbitration panel requires a genuinely ___ mediator who holds no financial stake in either party.", {"options": [{"id": "a", "label": "uninterested"}, {"id": "b", "label": "disinterested"}, {"id": "c", "label": "complimentary"}]}, {"correct_option": "b"}, 1.0, "'disinterested' means impartial/free of personal bias; 'uninterested' means bored/lacking curiosity.", "U"),
                    ("single_choice", "Listening and pronunciation training are ___ skills that reinforce each other.", {"options": [{"id": "a", "label": "complimentary"}, {"id": "b", "label": "complementary"}, {"id": "c", "label": "redundant"}]}, {"correct_option": "b"}, 1.0, "'complementary' means mutually completing or enhancing.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "C2-PRO-001-L01",
        "topic_code": "C2-PRO-001",
        "title": "Rhetorical Rhythm, Subtle Prosodic Irony & Adaptive Delivery",
        "summary": "Modulate tempo, pitch contour, and rhythmic balance to convey dry humour, nuanced reservation, and effortless intelligibility.",
        "language_policy": "en_first",
        "estimated_minutes": 18,
        "blocks": [
            ("heading", {"text": "1. Prosodic Nuance: Fall-Rise Reservation & Rhetorical Balance"}),
            ("paragraph", {
                "text_en": "In spoken English, the **fall-rise tone (↘↗)** signals unspoken reservation (*'The layout is clean...'* ↘↗ implying *'...but the logic has holes'*). Mastering rhythmic parallelism (tricolon pacing) and calibrating enunciation to diverse international audiences marks C2 oral delivery.",
                "text_vi": "Ngữ điệu xuống–lên (fall-rise) truyền đạt sự dè dặt ngầm mà không cần thêm từ phủ định thẳng thừng.",
            }),
            ("example", {"text": "'Well, it's **original**...' (fall-rise on 'original') → Politely implies doubt about practicality.", "translation_vi": "Chỉ thay đổi đường nét cao độ biến lời khen mặt chữ thành nhận xét dè dặt.", "note": "Attitudinal intonation."}),
            ("example", {"text": "Rhetorical tricolon: 'Clear in structure, | honest in evidence, | and built to endure.'", "translation_vi": "Nhịp ba vế cân xứng tạo độ vang và thuyết phục khi thuyết trình.", "note": "Rhetorical rhythm."}),
            ("example", {"text": "Audience accommodation: slowing consonant releases slightly and avoiding hyper-local slang in international rooms.", "translation_vi": "Điều chỉnh độ rõ linh hoạt theo người nghe toàn cầu.", "note": "Flexible intelligibility."}),
            ("common_errors", {"items": [
                {"wrong": "Assuming C2 pronunciation means imitating one regional accent while sacrificing clarity", "correct": "Prioritize rhythmic control, crisp focus stress, and effortless cross-accent intelligibility", "explanation": "C2 intelligibility is about communicative precision, never accent erasure."},
            ]}),
            ("transfer_task", {"prompt": "Record 'That's an ambitious forecast' twice in Speaking Studio: once with a crisp falling tone (genuine admiration) and once with a fall-rise tone (polite skepticism)."}),
        ],
        "exercises": [
            {
                "code": "C2-PRO-001-EX01",
                "type": "single_choice",
                "title": "Practice: Fall-Rise Intonation",
                "instructions": "Identify the pragmatic meaning of intonation contours.",
                "questions": [
                    ("single_choice", "A reviewer responds 'The prose reads smoothly...' with a pronounced fall-rise contour on 'smoothly'. What does the listener expect next?", {"options": [{"id": "a", "label": "Unconditional approval with no edits"}, {"id": "b", "label": "A qualifying 'but...' pointing to a substantive flaw"}, {"id": "c", "label": "A sudden topic change to weather"}]}, {"correct_option": "b"}, 1.0, "Fall-rise intonation conventionally primes the listener for a reservation or contrast.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "C2-LIS-001-L01",
        "topic_code": "C2-LIS-001",
        "title": "Multi-Speaker Synthesis, Allusion & Layered Understatement",
        "summary": "Synthesize rapid overlapping debates, catch cultural/historical allusions, and track subtle shifts in speaker alignment.",
        "language_policy": "en_first",
        "estimated_minutes": 20,
        "blocks": [
            ("heading", {"text": "1. Tracking Subtle Alignment & Allusion in Rapid Discourse"}),
            ("paragraph", {
                "text_en": "In unscripted C2 panels and podcasts, speakers interrupt, borrow each other's metaphors to invert them, and rely on **allusion** (*a Pyrrhic victory, crossing the Rubicon, chasing diminishing returns*) and **litotes** (*not altogether implausible*) to express finely calibrated positions.",
                "text_vi": "Nghe C2 đòi hỏi tổng hợp lập trường chồng chéo của nhiều người nói và giải mã nhanh các điển cố, lối nói phủ định kép (litotes).",
            }),
            ("example", {"text": "'Winning market share by burning cash at this rate risks a Pyrrhic victory.' → Victory whose cost outweighs its gain.", "translation_vi": "Chiến thắng nhưng trả giá quá đắt khiến lợi bất cập hại.", "note": "Allusion decoding."}),
            ("example", {"text": "'Her projection is not entirely without merit' (litotes) → Grudging, partial agreement.", "translation_vi": "Phủ định kép thể hiện sự thừa nhận dè dặt, không hoàn toàn nhiệt tình.", "note": "Litotes nuance."}),
            ("example", {"text": "Meta-synthesis: Panelist 1 and Panelist 3 agree on the diagnosis yet propose diametrically opposed remedies.", "translation_vi": "Tách điểm đồng thuận (chẩn đoán) khỏi điểm bất đồng (giải pháp).", "note": "Multi-speaker mapping."}),
            ("common_errors", {"items": [
                {"wrong": "Misreading litotes ('not unimpressive') as a negative verdict", "correct": "Parse double negatives carefully: 'not unimpressive' = genuinely/moderately impressive with understated restraint", "explanation": "Understatement is ubiquitous in C2 academic and British/international discourse."},
            ]}),
            ("transfer_task", {"prompt": "Complete the C2 Listening task in Listening Studio and summarize where the two panelists converge versus diverge."}),
        ],
        "exercises": [
            {
                "code": "C2-LIS-001-EX01",
                "type": "single_choice",
                "title": "Practice: Allusion & Litotes",
                "instructions": "Interpret C2 figurative and understated spoken expressions.",
                "questions": [
                    ("single_choice", "If a commentator describes an acquisition as 'a Pyrrhic victory', they mean:", {"options": [{"id": "a", "label": "An effortless triumph"}, {"id": "b", "label": "A win achieved at such high cost that it undermines the winner"}, {"id": "c", "label": "A regulatory cancellation"}]}, {"correct_option": "b"}, 1.0, "A Pyrrhic victory inflicts a devastating toll on the victor.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "C2-SPE-001-L01",
        "topic_code": "C2-SPE-001",
        "title": "Spontaneous Complex Discourse, Precision & Seamless Style Shifting",
        "summary": "Articulate fine shades of meaning spontaneously, deploy measured humour/understatement, and pivot register effortlessly.",
        "language_policy": "en_first",
        "estimated_minutes": 20,
        "blocks": [
            ("heading", {"text": "1. Precision Without Stiffness Across Registers"}),
            ("paragraph", {
                "text_en": "C2 speaking combines **conceptual precision** with **conversational agility**: moving seamlessly from an abstract principle to a vivid concrete analogy, qualifying claims on the fly (*to the extent that..., barring unforeseen shocks...*), and adjusting register instantaneously when the room shifts.",
                "text_vi": "Nói C2 kết hợp tư duy sắc bén với sự linh hoạt tự nhiên — chuyển mượt giữa khái niệm trừu tượng và ví dụ đời thường.",
            }),
            ("example", {"text": "To put it plainly — and at the risk of oversimplifying — reliability isn't a feature you bolt on at the end; it's an architectural posture.", "translation_vi": "Chủ động báo trước mức độ đơn giản hóa rồi đưa nhận định sắc gọn.", "note": "Metacommentary + crisp framing."}),
            ("example", {"text": "That's a tempting narrative, though I'd want to separate correlation from causality before we stake a budget on it.", "translation_vi": "Phản biện tự nhiên, không cứng nhắc mà vẫn giữ chuẩn lập luận chặt chẽ.", "note": "Spontaneous precision."}),
            ("example", {"text": "Measured self-deprecating humour lowers tension in expert discussions without undermining credibility.", "translation_vi": "Hài hước chừng mực giúp buổi thảo luận căng thẳng nhẹ nhàng hơn.", "note": "Pragmatic agility."}),
            ("common_errors", {"items": [
                {"wrong": "Reciting memorized essay paragraphs aloud so speech sounds robotic", "correct": "Anchor on 3 crisp concepts and formulate live around listener reactions", "explanation": "C2 fluency is genuinely interactive and responsive, never scripted recitation."},
            ]}),
            ("transfer_task", {"prompt": "Record a 2-minute spontaneous monologue in Speaking Studio comparing short-term efficiency vs. long-term resilience in a domain you know well."}),
        ],
        "exercises": [
            {
                "code": "C2-SPE-001-EX01",
                "type": "single_choice",
                "title": "Practice: Nuanced Spontaneous Qualification",
                "instructions": "Choose the expression that qualifies an argument with C2 precision.",
                "questions": [
                    ("single_choice", "Which phrasing best qualifies a sweeping claim during live debate?", {"options": [{"id": "a", "label": "Everything is completely wrong."}, {"id": "b", "label": "That holds true to the extent that incentives remain aligned; once scale introduces latency, the dynamic shifts."}, {"id": "c", "label": "Maybe yes, maybe no."}]}, {"correct_option": "b"}, 1.0, "Specifies exact boundary conditions ('to the extent that...', 'once...') with clarity.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "C2-REA-001-L01",
        "topic_code": "C2-REA-001",
        "title": "Ambiguity, Intertextuality & Multi-Source Critical Synthesis",
        "summary": "Unpack deliberate ambiguity, layered voice, and intertextual resonance across demanding analytical and literary texts.",
        "language_policy": "en_first",
        "estimated_minutes": 22,
        "blocks": [
            ("heading", {"text": "1. Reading Layered Voice & Deliberate Ambiguity"}),
            ("paragraph", {
                "text_en": "At C2, ambiguity is sometimes an error — and sometimes **the author's exact point**. Track **free indirect discourse** (where narrator voice merges subtly with a character's perspective), **intertextual echoes** that converse with earlier thinkers, and **structural irony** where a text's evidence quietly undercuts its own surface optimism.",
                "text_vi": "Đọc C2 phân biệt mơ hồ do viết kém với mơ hồ có chủ ý nghệ thuật/tu từ, đồng thời nhận diện giọng kể đa tầng.",
            }),
            ("example", {"text": "Surface praise undercut by detail: 'The monument stood magnificent, if one ignored the cracked plinth and the weeds reclaiming its steps.'", "translation_vi": "Chi tiết cụ thể phía sau âm thầm đảo ngược vẻ tráng lệ bề mặt.", "note": "Structural irony."}),
            ("example", {"text": "Intertextual tension: Echoing a famous slogan ('Move fast and break things') in a healthcare safety essay immediately triggers critical contrast.", "translation_vi": "Mượn khẩu hiệu quen thuộc đặt vào bối cảnh y tế để tạo phản đề ngầm.", "note": "Intertextuality."}),
            ("example", {"text": "Synthesizing divergent specialist texts requires mapping hidden definitions — two authors may use 'fluency' to mean completely different constructs.", "translation_vi": "Đối chiếu định nghĩa ngầm khi hai chuyên gia bất đồng.", "note": "Construct alignment."}),
            ("common_errors", {"items": [
                {"wrong": "Forcing a single flat literal reading onto an intentionally ironic or double-voiced passage", "correct": "Ask whose perspective is speaking and whether textual details reinforce or subvert the claim", "explanation": "Attuning to voice and irony unlocks C2 comprehension."},
            ]}),
            ("transfer_task", {"prompt": "Complete the C2 Reading task in Reading Workspace and explain how the passage's closing sentence reframes its opening claim."}),
        ],
        "exercises": [
            {
                "code": "C2-REA-001-EX01",
                "type": "reading_comprehension",
                "title": "Practice: Subverted Surface Tone",
                "instructions": "Analyze how detail interacts with surface claim.",
                "questions": [
                    ("reading_comprehension", "In 'The committee hailed the reform as a triumph of transparency, publishing its 400-page rationale at 11:55 p.m. on a holiday eve', the author's tone is:", {"options": [{"id": "a", "label": "Earnestly celebratory"}, {"id": "b", "label": "Dryly satirical, exposing the gap between rhetoric and behavior"}, {"id": "c", "label": "Technically neutral"}]}, {"correct_option": "b"}, 1.0, "Releasing a 400-page report at 11:55 p.m. before a holiday directly undercuts 'triumph of transparency'.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "C2-WRI-001-L01",
        "topic_code": "C2-WRI-001",
        "title": "Genre Mastery, Steelmanning Counterarguments & Stylistic Editing",
        "summary": "Craft authoritative prose by steelmanning counterarguments, varying sentence cadence, and editing ruthlessly for rhythm and voice.",
        "language_policy": "en_first",
        "estimated_minutes": 24,
        "blocks": [
            ("heading", {"text": "1. Steelmanning & Sentence-Cadence Editing"}),
            ("paragraph", {
                "text_en": "C2 argumentation never knocks down a weak caricature ('strawman'). Instead, **steelman** the strongest version of the opposing view before demonstrating why your thesis still holds under tighter scrutiny. During revision, vary **sentence length and rhythm**: follow a dense periodic sentence with a crisp short verdict.",
                "text_vi": "Lập luận đỉnh cao ở C2 là dựng phiên bản mạnh nhất của ý kiến phản đối (steelman) rồi phản biện sắc bén, kết hợp điều phối nhịp câu dài–ngắn.",
            }),
            ("example", {"text": "Cadence contrast: 'For all the computational power now available to translate raw sentences in milliseconds, real-time persuasion still hinges on shared subtext, timing, and trust. Machines bridge words; humans build credibility.'", "translation_vi": "Câu dài giàu tầng nghĩa kết bằng một câu ngắn gọn sắc bén tạo dư âm mạnh.", "note": "Long-short rhythmic cadence."}),
            ("example", {"text": "Steelmanning opener: 'The strongest case for automated grading rests not on perfection, but on speed and scalability at low marginal cost. Yet where productive nuance matters...'", "translation_vi": "Thừa nhận phiên bản thuyết phục nhất của đối lập trước khi khoanh vùng giới hạn.", "note": "Intellectual rigor."}),
            ("example", {"text": "Editorial pass checklist: Cut throat-clearing intros, verify exact verbs over weak 'be + noun', and read aloud for cadence.", "translation_vi": "Đọc to bản nháp cuối là cách nhanh nhất phát hiện nhịp câu vấp.", "note": "Self-editing craft."}),
            ("common_errors", {"items": [
                {"wrong": "Writing every sentence as a 40-word labyrinth that exhausts the reader", "correct": "Alternate complex analytical clauses with crisp punchy sentences", "explanation": "C2 style is effortless readability under high conceptual density."},
            ]}),
            ("transfer_task", {"prompt": "In Writing Workspace, write a 250-word C2 editorial essay that steelmans an opposing view, counters it with nuanced evidence, and ends with a resonant short closing sentence."}),
        ],
        "exercises": [
            {
                "code": "C2-WRI-001-EX01",
                "type": "single_choice",
                "title": "Practice: Steelmanning vs. Strawmanning",
                "instructions": "Identify rigorous C2 counterargument handling.",
                "questions": [
                    ("single_choice", "Which sentence best exemplifies 'steelmanning' an opposing argument?", {"options": [{"id": "a", "label": "Critics blindly ignore basic facts because they dislike progress."}, {"id": "b", "label": "At its strongest, the case for rapid deregulation emphasizes faster experimentation and lower entry barriers; nevertheless, unchecked externalities quickly erode public trust."}, {"id": "c", "label": "Some people disagree, which is unfortunate."}]}, {"correct_option": "b"}, 1.0, "Option (b) articulates the opponent's strongest premise fairly before introducing a principled counter-claim.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "C2-COM-001-L01",
        "topic_code": "C2-COM-001",
        "title": "Conversational Implicature, Relational Nuance & Audience Design",
        "summary": "Generate and decode Gricean implicature, tactful understatement, and multi-audience framing in delicate high-stakes interactions.",
        "language_policy": "en_first",
        "estimated_minutes": 20,
        "blocks": [
            ("heading", {"text": "1. Implicature & Multi-Stakeholder Audience Design"}),
            ("paragraph", {
                "text_en": "In delicate leadership, negotiation, and cross-cultural settings, meaning operates on two tracks: **what is explicitly stated** and **what is pragmatically implicated** (Gricean implicature). C2 communicators design messages that satisfy multiple audiences simultaneously — remaining candid with decision-makers, respectful to partners, and clear enough to prevent misinterpretation.",
                "text_vi": "Ngữ dụng C2 là nghệ thuật thiết kế thông điệp cho nhiều nhóm đối tượng cùng lúc: đủ tinh tế để giữ quan hệ nhưng không đánh mất sự trung thực.",
            }),
            ("example", {"text": "Gricean flouting (relevance/quantity): Asked 'Is Alex a strong strategist?', replying 'Alex is unfailingly punctual and always keeps tidy notes' implicates a polite 'no' regarding strategy.", "translation_vi": "Khen đúng một khía cạnh ngoài trọng tâm câu hỏi ngầm báo hiệu sự dè dặt về năng lực chính.", "note": "Implicature decoding."}),
            ("example", {"text": "Multi-audience design: Framing a post-mortem so executives see concrete risk controls, engineers see blameless root causes, and clients see restored reliability.", "translation_vi": "Thiết kế cùng một thông điệp đáp ứng trúng mối quan tâm của 3 nhóm người đọc.", "note": "Audience design."}),
            ("example", {"text": "Delicate boundary setting: 'I value our partnership too much to overpromise on a timeline we cannot reliably honor.'", "translation_vi": "Từ chối yêu cầu phi thực tế bằng cách neo ngay vào giá trị mối quan hệ dài hạn.", "note": "Relational precision."}),
            ("common_errors", {"items": [
                {"wrong": "Assuming pragmatic subtlety means evasive doublespeak", "correct": "Use relational tact to make difficult truths easier to hear and act upon—never to deceive", "explanation": "Ethical C2 pragmatics pairs clarity with empathy."},
            ]}),
            ("transfer_task", {"prompt": "Complete the C2 Communication scenario in Communication Studio: decline an unrealistic executive request while strengthening long-term trust."}),
        ],
        "exercises": [
            {
                "code": "C2-COM-001-EX01",
                "type": "single_choice",
                "title": "Practice: Conversational Implicature",
                "instructions": "Decode the pragmatic implicature.",
                "questions": [
                    ("single_choice", "A senior editor writes in a reference letter: 'Sam always arrived on time and formatted bibliographies neatly,' saying nothing about analytical depth. What is pragmatically implicated?", {"options": [{"id": "a", "label": "Sam is an extraordinary analyst."}, {"id": "b", "label": "The referee is damning with faint praise—signaling reservations about Sam's core analytical ability."}, {"id": "c", "label": "The referee forgot how to write."}]}, {"correct_option": "b"}, 1.0, "Flouting the maxim of quantity by praising only trivial attributes conventionally implicates reservations about core competence.", "U"),
                ],
            }
        ],
    },
]
