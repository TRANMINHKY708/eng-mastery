"""Original C1 lessons (8 topics across all 8 domains). Language policy: en_first."""

C1_LESSONS = [
    {
        "lesson_code": "C1-GRA-001-L01",
        "topic_code": "C1-GRA-001",
        "title": "Inverted Conditionals, Cleft Sentences & Information Packaging",
        "summary": "Control focus and formal cohesion using inverted conditionals (Should/Were/Had), it-/wh-clefts, fronting, and balanced nominalisation.",
        "language_policy": "en_first",
        "estimated_minutes": 22,
        "blocks": [
            ("heading", {"text": "1. Formal Conditional Inversion & Information Structure"}),
            ("paragraph", {
                "text_en": "At C1, grammar serves **information packaging** — deciding what is backgrounded (given) and what receives end-focus (new). Formal prose replaces 'if'-clauses with **inverted conditionals** (`Should you require...`, `Were the policy to pass...`, `Had they audited...`), highlights focal elements via **cleft sentences** (`It was the lack of observability that delayed recovery`), and condenses clauses through **nominalisation** without sacrificing clarity.",
                "text_vi": "Ghi chú nhanh: Ở C1, đảo ngữ câu điều kiện và câu chẻ (cleft) dùng để kiểm soát trọng tâm thông tin và nâng tính mạch lạc học thuật/chuyên nghiệp.",
            }),
            ("example", {"text": "Should any discrepancy arise during migration, the script halts automatically.", "translation_vi": "Nếu bất kỳ sai lệch nào phát sinh trong quá trình migration, script sẽ tự động dừng.", "note": "Formal 1st conditional inversion ('Should + S + V-base')."}),
            ("example", {"text": "Were we to adopt a microservice architecture prematurely, operational overhead would triple.", "translation_vi": "Nếu chúng ta áp dụng microservice quá sớm, chi phí vận hành sẽ tăng gấp ba.", "note": "Formal 2nd conditional inversion ('Were + S + to-V')."}),
            ("example", {"text": "What distinguishes durable mastery from fleeting familiarity is spaced retrieval under authentic conditions.", "translation_vi": "Điều phân biệt sự thành thạo bền vững với cảm giác quen mắt thoáng qua là truy xuất ngắt quãng trong ngữ cảnh thật.", "note": "Wh-cleft places heavy new information cleanly in end-focus position."}),
            ("common_errors", {"items": [
                {"wrong": "Should you will need assistance, contact support.", "correct": "Should you need assistance, contact support.", "explanation": "Never combine 'Should' with 'will' in an inverted conditional."},
                {"wrong": "Over-nominalisation: 'The facilitation of the optimization of the utilization of resources...'", "correct": "Streamlining how resources are allocated...", "explanation": "Use nominalisation selectively to link ideas, not to create opaque bureaucratese."},
            ]}),
            ("transfer_task", {"prompt": "Rewrite two ordinary workplace sentences: turn one into an inverted conditional ('Should...' or 'Were...') and one into an it-cleft or wh-cleft to spotlight the true root cause."}),
        ],
        "exercises": [
            {
                "code": "C1-GRA-001-EX01",
                "type": "fill_blank",
                "title": "Practice: Inverted Conditionals & Cleft Focus",
                "instructions": "Form accurate C1 formal inversions and cleft structures.",
                "questions": [
                    ("single_choice", "___ the board to reject the proposal, we have prepared a phased contingency plan.", {"options": [{"id": "a", "label": "Were"}, {"id": "b", "label": "Was"}, {"id": "c", "label": "Would"}]}, {"correct_option": "a"}, 1.0, "Formal 2nd conditional inversion always uses 'Were + subject + to-infinitive'.", "U"),
                    ("short_answer", "Rewrite formally starting with 'Should': 'If any further questions arise, please contact the editorial team.'", {"placeholder": "Should any further questions arise, ..."}, {"accepted_answers": ["Should any further questions arise, please contact the editorial team."]}, 2.0, "Invert 'Should' before the subject and drop 'if'.", "A"),
                ],
            }
        ],
    },
    {
        "lesson_code": "C1-VOC-001-L01",
        "topic_code": "C1-VOC-001",
        "title": "Semantic Prosody, Connotation & Evidential Stance Lexis",
        "summary": "Discriminate near-synonyms by connotation and semantic prosody, and deploy precise attribution verbs in synthesis.",
        "language_policy": "en_first",
        "estimated_minutes": 20,
        "blocks": [
            ("heading", {"text": "1. Semantic Prosody & Near-Synonym Discrimination"}),
            ("paragraph", {
                "text_en": "Words carry invisible **semantic prosody** — habitual positive, neutral, or negative company. For instance, *mitigate* and *exacerbate* collocate almost exclusively with negative nouns (*risk, inequality, damage*), whereas *foster* and *bolster* pair with desirable outcomes (*trust, resilience*). Similarly, attribution verbs signal evidential stance: *demonstrates* (strong endorsement) vs. *contends* (neutral/contested) vs. *insinuates* (skeptical).",
                "text_vi": "Sắc thái ngữ nghĩa ẩn (semantic prosody) quyết định tính tự nhiên ở C1 — ví dụ không dùng 'mitigate' với điều tích cực.",
            }),
            ("example", {"text": "Targeted mentoring can **foster** autonomy while **mitigating** early-career attrition.", "translation_vi": "Cố vấn có trọng tâm giúp nuôi dưỡng tính tự chủ đồng thời giảm nhẹ tỷ lệ nghỉ việc sớm.", "note": "Positive prosody ('foster') + negative-target mitigation ('mitigating')."}),
            ("example", {"text": "Compare: **persistent** (admirable determination) vs. **obstinate** (stubborn refusal to adapt).", "translation_vi": "Cặp từ gần nghĩa nhưng khác hoàn toàn chiều đánh giá.", "note": "Connotation precision."}),
            ("example", {"text": "While Nguyen (2025) **contends** that immersion alone suffices, Patel's longitudinal data **corroborates** explicit form-focused instruction.", "translation_vi": "'contends' = tranh luận/khẳng định còn tranh cãi; 'corroborates' = củng cố thêm bằng chứng.", "note": "Academic attribution verbs."}),
            ("common_errors", {"items": [
                {"wrong": "This policy caused many wonderful opportunities.", "correct": "This policy created / generated numerous opportunities.", "explanation": "'cause' typically has negative semantic prosody (cause damage, cause delays)."},
            ]}),
            ("transfer_task", {"prompt": "Write 3 sentences contrasting near-synonyms (e.g., assert vs. demonstrate; meticulous vs. pedantic; mitigate vs. exacerbate) in realistic academic or workplace contexts."}),
        ],
        "exercises": [
            {
                "code": "C1-VOC-001-EX01",
                "type": "single_choice",
                "title": "Practice: Semantic Prosody & Attribution",
                "instructions": "Select the lexically precise option.",
                "questions": [
                    ("single_choice", "Unchecked scope changes will inevitably ___ existing schedule delays.", {"options": [{"id": "a", "label": "foster"}, {"id": "b", "label": "exacerbate"}, {"id": "c", "label": "corroborate"}]}, {"correct_option": "b"}, 1.0, "'exacerbate' means to make a negative condition worse.", "U"),
                    ("single_choice", "Which adjective carries the most favorable connotation for careful attention to detail?", {"options": [{"id": "a", "label": "pedantic"}, {"id": "b", "label": "nitpicky"}, {"id": "c", "label": "meticulous"}]}, {"correct_option": "c"}, 1.0, "'meticulous' praises thoroughness; 'pedantic/nitpicky' imply excessive fussiness.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "C1-PRO-001-L01",
        "topic_code": "C1-PRO-001",
        "title": "Prominence, Strategic Pausing & Presentation Prosody",
        "summary": "Use pitch prominence, rhythmic chunking, and deliberate pauses to clarify dense multi-clause spoken discourse.",
        "language_policy": "en_first",
        "estimated_minutes": 18,
        "blocks": [
            ("heading", {"text": "1. Structuring Complex Spoken Ideas Through Prosody"}),
            ("paragraph", {
                "text_en": "When delivering C1 presentations or complex explanations, rushing through multi-clause sentences overloads listeners. Use **thought-group chunking**, **micro-pauses** before key takeaways, and **pitch step-up** to mark topic transitions while maintaining natural international intelligibility.",
                "text_vi": "Ở C1, tốc độ nhanh không đồng nghĩa với lưu loát — kiểm soát nhịp nghỉ và điểm nhấn âm điệu mới tạo uy lực truyền đạt.",
            }),
            ("example", {"text": "What matters most | — and this is often overlooked — | is **retention over months**, | not a single high quiz score.", "translation_vi": "Hạ cao độ nhẹ ở vế chêm giữa, rồi nâng rõ ở cụm trọng tâm.", "note": "Parenthetical pitch drop + focal prominence."}),
            ("example", {"text": "High key (raised pitch onset) signals a brand-new section; low termination signals topic closure.", "translation_vi": "Mở cao độ nhẹ khi sang phần mới và hạ giọng gọn khi chốt ý.", "note": "Paratone / discourse prosody."}),
            ("example", {"text": "Fast connected speech listening cue: 'could have been' → /ˈkʊdəvbɪn/ or /ˈkʊdəbɪn/.", "translation_vi": "Nhận diện chuỗi giảm âm nhanh trong bài giảng bản ngữ.", "note": "Receptive connected speech mastery."}),
            ("common_errors", {"items": [
                {"wrong": "Speaking in one breathless run-on monotone during formal presentations", "correct": "Pause 0.5–1 second before and after your central claim", "explanation": "Strategic silence gives listeners processing time and conveys authority."},
            ]}),
            ("transfer_task", {"prompt": "Record a 60-second executive summary in Speaking Studio marking at least three deliberate pauses and one parenthetical pitch drop."}),
        ],
        "exercises": [
            {
                "code": "C1-PRO-001-EX01",
                "type": "single_choice",
                "title": "Practice: Presentation Prosody",
                "instructions": "Identify effective C1 prosodic control.",
                "questions": [
                    ("single_choice", "How do skilled speakers vocally distinguish a parenthetical aside ('— though preliminary —') inside a complex sentence?", {"options": [{"id": "a", "label": "Shouting it at maximum volume"}, {"id": "b", "label": "Slightly lower pitch and slightly quicker tempo, returning to main pitch afterward"}, {"id": "c", "label": "Skipping all pauses before and after the sentence"}]}, {"correct_option": "b"}, 1.0, "Pitch subordination cleanly separates asides from the main clause.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "C1-LIS-001-L01",
        "topic_code": "C1-LIS-001",
        "title": "Dense Authentic Speech: Implicit Assumptions & Critical Evaluation",
        "summary": "Track unstated premises, subtle irony, and argument strength during extended technical or policy discussions.",
        "language_policy": "en_first",
        "estimated_minutes": 20,
        "blocks": [
            ("heading", {"text": "1. Listening Between the Lines for Premises & Limitations"}),
            ("paragraph", {
                "text_en": "C1 listening demands evaluating **what is left unsaid**: unstated assumptions, sample bias, subtle understatement, and rhetorical hedges. Ask three critical questions as you listen: *What evidence supports this? What alternative explanation is omitted? Is the speaker's tone sincere or dryly ironic?*",
                "text_vi": "Lắng nghe phản biện ở C1 tập trung vào tiền đề ngầm, giới hạn dữ liệu và sắc thái mỉa mai tinh tế.",
            }),
            ("example", {"text": "'Our survey of existing paid subscribers showed 94% satisfaction' → Unstated limitation: survivorship/selection bias (churned users were not surveyed).", "translation_vi": "Phát hiện thiên lệch mẫu ngay trong phát biểu tưởng như khách quan.", "note": "Critical listening."}),
            ("example", {"text": "'Well, launching without a rollback plan was certainly one way to keep the weekend lively.' → Dry understatement criticizing recklessness.", "translation_vi": "Lời nói giảm mang hàm ý phê phán sắc bén.", "note": "Detecting irony/understatement."}),
            ("example", {"text": "Discourse markers of subtle retreat: 'To be fair...', 'That said...', 'In fairness to the vendor...'", "translation_vi": "Tín hiệu người nói bắt đầu cân bằng lại nhận định vừa đưa ra.", "note": "Tracking stance shifts."}),
            ("common_errors", {"items": [
                {"wrong": "Taking ironic understatement at face value because the words look positive", "correct": "Check mismatch between cheerful wording ('keep the weekend lively') and negative context ('outage without rollback')", "explanation": "Context–wording mismatch is the primary cue for irony."},
            ]}),
            ("transfer_task", {"prompt": "Complete the C1 Listening task in Listening Studio and write down one unstated assumption made by the speaker."}),
        ],
        "exercises": [
            {
                "code": "C1-LIS-001-EX01",
                "type": "single_choice",
                "title": "Practice: Detecting Unstated Assumptions",
                "instructions": "Evaluate a spoken executive claim critically.",
                "questions": [
                    ("single_choice", "Speaker: 'Employees who attend our voluntary 7 a.m. leadership seminar earn faster promotions, proving the seminar boosts leadership ability.' What critical flaw is unaddressed?", {"options": [{"id": "a", "label": "Self-selection bias: already highly motivated staff may disproportionately attend."}, {"id": "b", "label": "7 a.m. is in the morning."}, {"id": "c", "label": "Promotions do not exist."}]}, {"correct_option": "a"}, 1.0, "Correlation between voluntary attendance and promotion ignores self-selection bias.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "C1-SPE-001-L01",
        "topic_code": "C1-SPE-001",
        "title": "Precise Reformulation & Handling Challenging Follow-Up Questions",
        "summary": "Translate specialist ideas for non-specialists, buy thinking time gracefully, and answer skeptical questions without defensiveness.",
        "language_policy": "en_first",
        "estimated_minutes": 18,
        "blocks": [
            ("heading", {"text": "1. Reformulating Under Pressure & Answering Tough Q&A"}),
            ("paragraph", {
                "text_en": "In high-stakes Q&A, C1 speakers avoid defensive reactions. Use a four-step response architecture: **Validate the premise → State the core answer concisely → Provide one concrete anchor → Acknowledge any boundary or trade-off**.",
                "text_vi": "Khi đối mặt câu hỏi hóc búa, tránh phòng thủ hay vòng vo — công nhận trọng tâm câu hỏi, trả lời thẳng rồi nêu giới hạn minh bạch.",
            }),
            ("example", {"text": "Put simply for non-engineers, database indexing works like the index at the back of a textbook — it prevents scanning every single page.", "translation_vi": "Diễn giải lại khái niệm kỹ thuật cho đối tượng ngoài ngành.", "note": "Audience-tailored reformulation."}),
            ("example", {"text": "That goes straight to the core trade-off. In the short term, yes, migration slows feature delivery by two weeks; over twelve months, it eliminates recurring downtime.", "translation_vi": "Trả lời thẳng câu hỏi khó bằng thừa nhận đánh đổi ngắn hạn và lợi ích dài hạn.", "note": "Non-defensive Q&A."}),
            ("example", {"text": "I want to distinguish two separate issues here: first, model accuracy; second, user privacy governance.", "translation_vi": "Tách hai vấn đề đang bị gộp chung trong câu hỏi của đối phương.", "note": "Precision framing."}),
            ("common_errors", {"items": [
                {"wrong": "Answering a tough question with vague jargon to hide uncertainty", "correct": "State clearly what is known and what requires further verification ('We have data on X; we are still validating Y')", "explanation": "Intellectual honesty signals C1 authority."},
            ]}),
            ("transfer_task", {"prompt": "Record a 90-second response in Speaking Studio answering a skeptical stakeholder who asks: 'Why invest time in systematic English foundations when translation tools exist?'"}),
        ],
        "exercises": [
            {
                "code": "C1-SPE-001-EX01",
                "type": "single_choice",
                "title": "Practice: Handling Tough Q&A",
                "instructions": "Select the strongest C1 response strategy.",
                "questions": [
                    ("single_choice", "A panelist asks a double-barreled question conflating budget risk and security compliance. Best opening:", {"options": [{"id": "a", "label": "Your question makes no sense."}, {"id": "b", "label": "That raises two distinct points—cost predictability and security compliance—so let me address each in turn."}, {"id": "c", "label": "Everything is totally fine on both fronts."}]}, {"correct_option": "b"}, 1.0, "Separating conflated issues demonstrates calm, structured C1 control.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "C1-REA-001-L01",
        "topic_code": "C1-REA-001",
        "title": "Rhetorical Organisation, Ideological Framing & Subtext",
        "summary": "Analyze how lexical framing, structural sequencing, and omissions guide reader judgment in demanding articles and policy essays.",
        "language_policy": "en_first",
        "estimated_minutes": 20,
        "blocks": [
            ("heading", {"text": "1. Deconstructing Rhetorical Strategy in Demanding Prose"}),
            ("paragraph", {
                "text_en": "C1 readers examine not merely *what* a text argues, but **how its rhetoric constructs persuasion**: framing metaphors (*data is oil* vs. *data is toxic waste*), strategic concessions placed early to build ethos, and passive constructions that obscure agency (*mistakes were made*).",
                "text_vi": "Đọc sâu C1 phân tích cả phép ẩn dụ định khung, cách dùng bị động ẩn tác nhân và cấu trúc lập luận của tác giả.",
            }),
            ("example", {"text": "Compare framing: 'regulatory burden' (frames rules as heavy obstacles) vs. 'public-interest safeguards' (frames the same rules as protection).", "translation_vi": "Cùng một chính sách nhưng chọn cụm danh từ khác nhau định hướng cảm xúc người đọc hoàn toàn khác.", "note": "Lexical framing."}),
            ("example", {"text": "Agentless passive: 'Customer records were inadvertently exposed' obscures who failed to secure the endpoint.", "translation_vi": "Câu bị động ẩn chủ thể thường xuất hiện trong thông cáo xử lý khủng hoảng.", "note": "Agency omission."}),
            ("example", {"text": "Rhetorical sequencing: Opening with a vivid anecdote before presenting aggregate statistics anchors emotional salience first.", "translation_vi": "Thứ tự dẫn chuyện tạo hiệu ứng neo nhận thức.", "note": "Structural analysis."}),
            ("common_errors", {"items": [
                {"wrong": "Summarizing only surface facts when asked to evaluate rhetorical effectiveness or bias", "correct": "Cite specific lexical choices, omissions, or structural moves as textual evidence", "explanation": "C1 evaluation must be anchored in concrete linguistic evidence."},
            ]}),
            ("transfer_task", {"prompt": "Complete the C1 Reading task in Reading Workspace and identify one framing metaphor and one omitted counter-perspective."}),
        ],
        "exercises": [
            {
                "code": "C1-REA-001-EX01",
                "type": "reading_comprehension",
                "title": "Practice: Framing & Agency",
                "instructions": "Analyze the rhetorical effect of a press statement.",
                "questions": [
                    ("reading_comprehension", "Why might a corporate statement write 'Errors occurred during the transition' instead of 'Our engineering team misconfigured the billing service'?", {"options": [{"id": "a", "label": "To provide more technical precision"}, {"id": "b", "label": "To downplay direct institutional agency and soften accountability"}, {"id": "c", "label": "Because active voice is ungrammatical in English"}]}, {"correct_option": "b"}, 1.0, "Nominalized/intransitive phrasing ('Errors occurred') removes explicit human agency.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "C1-WRI-001-L01",
        "topic_code": "C1-WRI-001",
        "title": "Multi-Source Synthesis, Thematic Progression & Concise Revision",
        "summary": "Synthesize multiple perspectives around analytical themes rather than source-by-source summaries, maintaining cohesive thematic progression.",
        "language_policy": "en_first",
        "estimated_minutes": 22,
        "blocks": [
            ("heading", {"text": "1. Theme-Driven Synthesis & Given-to-New Cohesion"}),
            ("paragraph", {
                "text_en": "Weak synthesis lists Source A, then Source B, then Source C in isolation. C1 synthesis organizes paragraphs around **analytical themes** and brings sources into dialogue (*While Source A attributes X to..., Source B demonstrates that...*). Maintain smooth **thematic progression** so each sentence's opening echoes prior context before introducing new insight.",
                "text_vi": "Tổng hợp nhiều nguồn chuẩn C1 đi theo trục luận điểm (so sánh–đối chiếu các nguồn trong cùng đoạn), không tóm tắt rời rạc từng bài.",
            }),
            ("example", {"text": "Both Tran (2024) and Miller (2025) underscore spaced retrieval; however, they diverge sharply on whether automated feedback fosters or erodes learner metacognition.", "translation_vi": "Đưa hai nguồn vào đối thoại trực tiếp ngay trong câu chủ đề.", "note": "Synthesizing convergence and divergence."}),
            ("example", {"text": "Concision edit: 'Due to the fact that there was a lack of reliable data' → 'Because reliable data were lacking' (12 words → 5 words).", "translation_vi": "Cắt cụm từ rườm rà mà vẫn giữ sắc thái trang trọng.", "note": "Stylistic economy."}),
            ("example", {"text": "Attribution discipline: Always distinguish your analytical voice from the cited author's claim.", "translation_vi": "Tách rõ giọng phân tích của bạn và quan điểm trích dẫn.", "note": "Academic integrity."}),
            ("common_errors", {"items": [
                {"wrong": "Writing a 'patchwork summary' (Paragraph 1 = Author A; Paragraph 2 = Author B) with no cross-comparison", "correct": "Organize paragraphs by tension/criterion and compare both authors within each paragraph", "explanation": "Synthesis requires integration, not sequential book reports."},
            ]}),
            ("transfer_task", {"prompt": "Draft a 220-word synthesis paragraph in Writing Workspace comparing two competing views on standardized language exams vs. portfolio-based mastery evidence, then revise it to cut 15% wordiness."}),
        ],
        "exercises": [
            {
                "code": "C1-WRI-001-EX01",
                "type": "single_choice",
                "title": "Practice: Concision & Synthesis",
                "instructions": "Select the most concise, cohesive C1 revision.",
                "questions": [
                    ("single_choice", "Which revision eliminates wordiness without losing formal precision? Original: 'In spite of the fact that the initial pilot was small in scale, it produced results that were encouraging.'", {"options": [{"id": "a", "label": "Although the initial pilot was small, its results were encouraging."}, {"id": "b", "label": "Pilot small, results okay."}, {"id": "c", "label": "Despite the fact of the smallness of the pilot, encouraging results were produced by it."}]}, {"correct_option": "a"}, 1.0, "Option (a) cuts deadwood ('In spite of the fact that', 'in scale') while preserving formal register.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "C1-COM-001-L01",
        "topic_code": "C1-COM-001",
        "title": "Face-Saving Diplomacy, Conflict Resolution & Cross-Cultural Subtext",
        "summary": "Navigate high-stakes disagreement and cross-cultural differences in directness while preserving trust and clarity.",
        "language_policy": "en_first",
        "estimated_minutes": 18,
        "blocks": [
            ("heading", {"text": "1. Calibrating Directness Across Low-Context & High-Context Cultures"}),
            ("paragraph", {
                "text_en": "Communication norms vary sharply even among proficient English speakers: low-context styles prize explicit candor, while high-context styles rely on relational cushioning and face-saving indirectness. At C1, you consciously **adapt framing** — explicitly naming shared goals, de-escalating defensiveness, and verifying mutual alignment without ambiguity.",
                "text_vi": "C1 Pragmatics giúp bạn giữ được cả **sự rõ ràng (không gây hiểu nhầm)** lẫn **sự tinh tế giữ thể diện (face-saving)** khi xử lý xung đột.",
            }),
            ("example", {"text": "De-escalation: 'It sounds like we both care deeply about reliability — where we differ is simply how to sequence the migration.'", "translation_vi": "Tái định khung mâu thuẫn từ đối đầu cá nhân sang khác biệt về trình tự thực hiện.", "note": "Interest-based reframing."}),
            ("example", {"text": "Explicit alignment check after indirect discussion: 'Just so we leave with total clarity on next steps, are we agreed that Feature X moves to Q2?'", "translation_vi": "Chốt lại tường minh sau cuộc họp nhiều ẩn ý để tránh hiểu nhầm hành động.", "note": "Bridging high- and low-context norms."}),
            ("example", {"text": "Softening downward negative feedback: 'I appreciate the ownership you took here; let's look together at how we can tighten stakeholder updates next sprint.'", "translation_vi": "Ghi nhận nỗ lực + chuyển hướng sang giải pháp tương lai.", "note": "Relational face protection."}),
            ("common_errors", {"items": [
                {"wrong": "Being so indirect to avoid conflict that the listener walks away thinking you agreed", "correct": "Pair respectful tone with crystal-clear, verifiable action commitments", "explanation": "Diplomacy should reduce friction, never obscure critical decisions."},
            ]}),
            ("transfer_task", {"prompt": "Complete the C1 Communication scenario in Communication Studio resolving a cross-team ownership conflict diplomatically yet decisively."}),
        ],
        "exercises": [
            {
                "code": "C1-COM-001-EX01",
                "type": "single_choice",
                "title": "Practice: High-Stakes Diplomacy",
                "instructions": "Choose the phrasing that protects rapport without sacrificing clarity.",
                "questions": [
                    ("single_choice", "Two teams are blaming each other for a missed client handoff. Best C1 intervention:", {"options": [{"id": "a", "label": "Team B clearly dropped the ball here."}, {"id": "b", "label": "Rather than litigating yesterday's handoff, let's clarify the exact ownership checklist so tomorrow's delivery is airtight."}, {"id": "c", "label": "Let's not talk about the missed handoff at all."}]}, {"correct_option": "b"}, 1.0, "Redirects blame into concrete shared accountability without dodging the problem.", "U"),
                ],
            }
        ],
    },
]
