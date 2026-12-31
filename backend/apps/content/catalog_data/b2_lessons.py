"""Original B2 lessons (8 topics across all 8 domains). Language policy: bilingual."""

B2_LESSONS = [
    {
        "lesson_code": "B2-GRA-001-L01",
        "topic_code": "B2-GRA-001",
        "title": "Third & Mixed Conditionals, Modal Perfect & Negative Inversion",
        "summary": "Làm chủ câu điều kiện loại 3/hỗn hợp, động từ khuyết thiếu hoàn thành (must/can't/should have) và đảo ngữ nhấn mạnh.",
        "language_policy": "bilingual",
        "estimated_minutes": 20,
        "blocks": [
            ("heading", {"text": "1. Counterfactual Reasoning & Emphatic Inversion"}),
            ("paragraph", {
                "text_en": "Use the **Third Conditional** (`If + Past Perfect, would have + V3`) for unreal past cause → past outcome, and **Mixed Conditionals** (`If + Past Perfect, would + V-base`) for unreal past cause → present outcome. Use **Modal Perfects** (*must have / can't have / might have + V3*) for past deduction, and **Negative Inversion** (*Not only did..., Rarely have...*) for formal emphasis.",
                "text_vi": "Câu điều kiện hỗn hợp nối nguyên nhân quá khứ với kết quả hiện tại; đảo ngữ phủ định đưa trạng từ hạn định lên đầu câu kèm đảo trợ động từ trước chủ ngữ.",
            }),
            ("example", {"text": "If we had backed up the database, we wouldn't have lost yesterday's logs.", "translation_vi": "Nếu ta đã sao lưu CSDL thì đã không mất log hôm qua.", "note": "Third conditional (past -> past)."}),
            ("example", {"text": "If I had accepted that role in London, I would live there now.", "translation_vi": "Nếu trước kia tôi nhận vị trí ở London thì giờ tôi đang sống ở đó.", "note": "Mixed conditional (past -> present)."}),
            ("example", {"text": "Not only did the prototype pass every test, but it also cut latency in half.", "translation_vi": "Bản mẫu không chỉ vượt qua mọi bài kiểm thử mà còn giảm một nửa độ trễ.", "note": "Negative inversion: Not only + auxiliary + subject + base verb."}),
            ("common_errors", {"items": [
                {"wrong": "If I would have known, I would have called you.", "correct": "If I had known, I would have called you.", "explanation": "Never put 'would have' in the if-clause."},
                {"wrong": "Not only she speaks French, but also German.", "correct": "Not only does she speak French, but she also speaks German.", "explanation": "Fronting 'Not only' requires subject-auxiliary inversion."},
            ]}),
            ("transfer_task", {"prompt": "Write 3 sentences: one third conditional, one mixed conditional, and one formal negative inversion ('Rarely have I...' or 'Not only did...')."}),
        ],
        "exercises": [
            {
                "code": "B2-GRA-001-EX01",
                "type": "fill_blank",
                "title": "Practice: Conditionals, Modal Perfect & Inversion",
                "instructions": "Apply accurate B2 counterfactual and emphatic syntax.",
                "questions": [
                    ("single_choice", "If we ___ the backups last week, the data would still be intact today.", {"options": [{"id": "a", "label": "verified"}, {"id": "b", "label": "had verified"}, {"id": "c", "label": "would have verified"}]}, {"correct_option": "b"}, 1.0, "Mixed conditional requires Past Perfect ('had verified') in the if-clause.", "U"),
                    ("short_answer", "Rewrite with formal inversion (start with 'Had'): 'If I had realized the risk, I would have paused the launch.'", {"placeholder": "Had I ..."}, {"accepted_answers": ["Had I realized the risk, I would have paused the launch.", "Had I realised the risk, I would have paused the launch."]}, 2.0, "Formal inversion omits 'if' and fronts 'Had'.", "A"),
                    ("single_choice", "The streets are completely dry, so it ___ rained heavily overnight.", {"options": [{"id": "a", "label": "must have"}, {"id": "b", "label": "can't have"}, {"id": "c", "label": "should have"}]}, {"correct_option": "b"}, 1.0, "'can't have + V3' expresses strong logical impossibility about the past.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "B2-VOC-001-L01",
        "topic_code": "B2-VOC-001",
        "title": "Precision, Register Shift, Paraphrase & Dependent Prepositions",
        "summary": "Thay thế từ chung chung (good/bad/big) bằng từ chính xác theo văn phong, làm chủ giới từ đi kèm và kỹ năng diễn giải lại.",
        "language_policy": "bilingual",
        "estimated_minutes": 18,
        "blocks": [
            ("heading", {"text": "1. Avoiding Generic Repetition & Mastering Dependent Prepositions"}),
            ("paragraph", {
                "text_en": "B2 lexical competence shows in **precision** (*substantial impact* instead of *big effect*), **register control** (*investigate* vs. *look into*), and accurate **dependent prepositions** (*contribute to, result in, cope with, insist on, depend on*).",
                "text_vi": "Thay vì lặp lại 'very good / very big / a lot of', chọn từ vựng đúng sắc thái và đúng giới từ đi kèm sẽ nâng tầm bài viết/nói lên rõ rệt.",
            }),
            ("example", {"text": "Informal: We need to **look into** this problem. → Formal: We must **investigate** the root cause of this discrepancy.", "translation_vi": "Chuyển đổi mượt từ sắc thái khẩu ngữ sang văn phong báo cáo.", "note": "Register shift."}),
            ("example", {"text": "Poor sleep can **result in** slower decision-making and **contribute to** burnout.", "translation_vi": "Ngủ kém có thể dẫn đến ra quyết định chậm hơn và góp phần gây kiệt sức.", "note": "Dependent prepositions: result IN (dẫn tới), contribute TO (góp phần vào)."}),
            ("example", {"text": "The proposal had a **viable** budget and **measurable** outcomes.", "translation_vi": "Đề xuất có ngân sách khả thi và kết quả đo lường được.", "note": "Precise professional adjectives."}),
            ("common_errors", {"items": [
                {"wrong": "We discussed about the budget.", "correct": "We discussed the budget.", "explanation": "'discuss' is transitive — NEVER add 'about' after 'discuss'."},
                {"wrong": "It depends of the weather.", "correct": "It depends on the weather.", "explanation": "Always 'depend on'."},
            ]}),
            ("transfer_task", {"prompt": "Paraphrase this informal sentence into formal B2 register: 'A lot of people think that working too much makes bad health and big stress.'"}),
        ],
        "exercises": [
            {
                "code": "B2-VOC-001-EX01",
                "type": "single_choice",
                "title": "Practice: Dependent Prepositions & Precision",
                "instructions": "Select the accurate preposition and register-appropriate verb.",
                "questions": [
                    ("single_choice", "Lack of testing can result ___ costly production outages.", {"options": [{"id": "a", "label": "from"}, {"id": "b", "label": "in"}, {"id": "c", "label": "to"}]}, {"correct_option": "b"}, 1.0, "'result in' introduces an effect; 'result from' introduces a cause.", "U"),
                    ("error_correction", "Remove the unnecessary preposition: 'We will discuss about the roadmap tomorrow.'", {"placeholder": "Corrected sentence"}, {"accepted_answers": ["We will discuss the roadmap tomorrow."]}, 2.0, "'discuss' takes a direct object with no 'about'.", "A"),
                ],
            }
        ],
    },
    {
        "lesson_code": "B2-PRO-001-L01",
        "topic_code": "B2-PRO-001",
        "title": "Contrastive Focus Stress, Assimilation & Discourse Intonation",
        "summary": "Dùng trọng âm tương phản để nhấn đúng trọng tâm thông tin mới và nhận diện hiện tượng đồng hóa/lược âm.",
        "language_policy": "bilingual",
        "estimated_minutes": 16,
        "blocks": [
            ("heading", {"text": "1. Shifting Meaning Through Contrastive Stress"}),
            ("paragraph", {
                "text_en": "In English discourse, pitch prominence highlights **new or contrasted information**. Moving the tonic stress in the exact same sentence completely changes the implied contrast. In rapid speech, adjacent consonants also undergo **assimilation** (*good boy* → /ɡʊb bɔɪ/) and **elision** (*next week* → /neks wiːk/).",
                "text_vi": "Chỉ cần đổi từ được nhấn trọng âm trong câu, thông điệp ngầm hiểu sẽ thay đổi hoàn toàn.",
            }),
            ("example", {"text": "I asked for **THREE** copies (not two). vs. I asked for three **COPIES** (not originals).", "translation_vi": "Nhấn vào đúng từ chứa thông tin cần đính chính hoặc làm nổi bật.", "note": "Contrastive focus stress."}),
            ("example", {"text": "Next week (/neks wiːk/) — /t/ elides naturally between /s/ and /w/.", "translation_vi": "Lược âm /t/ giữa hai phụ âm là hiện tượng tự nhiên trong nói nhanh.", "note": "Elision awareness boosts listening comprehension."}),
            ("example", {"text": "Rising tone on incomplete list items; falling tone on final certainty.", "translation_vi": "Ngữ điệu lên nhẹ khi ý chưa hết và hạ giọng dứt khoát khi kết luận.", "note": "Discourse intonation signals turn structure."}),
            ("common_errors", {"items": [
                {"wrong": "Đọc đều ngang không nhấn từ tương phản khi đính chính thông tin", "correct": "Nâng cao độ nhẹ và kéo dài nguyên âm của từ trọng tâm mới", "explanation": "Giúp người nghe nắm ngay điểm bạn muốn nhấn mạnh."},
            ]}),
            ("transfer_task", {"prompt": "Read aloud 'We didn't promise to finish it on Monday' twice: once stressing 'promise' and once stressing 'Monday', and note the difference in implied meaning."}),
        ],
        "exercises": [
            {
                "code": "B2-PRO-001-EX01",
                "type": "single_choice",
                "title": "Practice: Contrastive Focus Stress",
                "instructions": "Determine the implied contrast from the stressed word.",
                "questions": [
                    ("single_choice", "Speaker stresses: 'Linh booked the **HOTEL**, not...' Which continuation fits?", {"options": [{"id": "a", "label": "...not Minh."}, {"id": "b", "label": "...not the flight."}, {"id": "c", "label": "...not canceled it."}]}, {"correct_option": "b"}, 1.0, "Stressing 'HOTEL' contrasts the object booked against another item (the flight).", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "B2-LIS-001-L01",
        "topic_code": "B2-LIS-001",
        "title": "Listening to Lectures & Debates: Claims, Evidence & Counterarguments",
        "summary": "Tách rõ luận điểm (claim), dẫn chứng (evidence) và phản biện (counterargument) trong bài giảng và thảo luận nhiều người.",
        "language_policy": "bilingual",
        "estimated_minutes": 18,
        "blocks": [
            ("heading", {"text": "1. Mapping Multi-Speaker Arguments in Real Time"}),
            ("paragraph", {
                "text_en": "In B2 lectures and debates, speakers signpost argument shifts: **concession** (*Admittedly..., Granted...*), **rebuttal** (*Even so..., That overlooks...*), and **evidence** (*A longitudinal study found...*). Track who agrees with whom and where they diverge.",
                "text_vi": "Khi nghe tranh luận nhiều người, hãy dùng ký hiệu viết tắt (+ đồng ý, - phản bác, ? nghi ngờ) cạnh tên từng người nói.",
            }),
            ("example", {"text": "Admittedly, automation reduces routine errors; even so, human oversight remains indispensable for edge cases.", "translation_vi": "Phải thừa nhận tự động hóa giảm lỗi lặp lại; dù vậy sự giám sát của con người vẫn không thể thiếu với tình huống ngoại lệ.", "note": "Concession + rebuttal structure."}),
            ("example", {"text": "Speaker A attributes the delay to scope creep, whereas Speaker B points to understaffed QA.", "translation_vi": "Tách biệt rõ nguyên nhân mỗi người đưa ra.", "note": "Compare speakers accurately."}),
            ("example", {"text": "The data suggests a correlation, though it does not prove causation.", "translation_vi": "Dữ liệu gợi ý mối tương quan chứ chưa chứng minh quan hệ nhân quả.", "note": "Distinguish strong claims from hedged claims."}),
            ("common_errors", {"items": [
                {"wrong": "Gán ý kiến mà diễn giả trích dẫn để phản bác thành quan điểm của chính diễn giả", "correct": "Chú ý khung dẫn 'Critics argue that..., however...'", "explanation": "Phân biệt 'ý của người khác được nhắc tới' và 'lập trường của người nói'."},
            ]}),
            ("transfer_task", {"prompt": "Complete the B2 Listening task in Listening Studio and separate the speaker's concession from their core claim."}),
        ],
        "exercises": [
            {
                "code": "B2-LIS-001-EX01",
                "type": "single_choice",
                "title": "Practice: Concession vs. Stance",
                "instructions": "Identify the speaker's true stance.",
                "questions": [
                    ("single_choice", "'Granted, open-plan offices encourage quick chats, yet most engineers report sharper focus in quiet zones.' The speaker primarily emphasizes:", {"options": [{"id": "a", "label": "Open-plan offices are universally superior."}, {"id": "b", "label": "Quiet zones support deeper focus despite quick-chat benefits of open offices."}, {"id": "c", "label": "Engineers dislike talking to colleagues."}]}, {"correct_option": "b"}, 1.0, "'Granted...' concedes a point; the core stance follows 'yet'.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "B2-SPE-001-L01",
        "topic_code": "B2-SPE-001",
        "title": "Structured Mini-Presentations, Signposting & Negotiation",
        "summary": "Trình bày bài nói ngắn có cấu trúc rõ ràng, dùng từ dẫn đường (signposting) và thương lượng đánh đổi chuyên nghiệp.",
        "language_policy": "bilingual",
        "estimated_minutes": 18,
        "blocks": [
            ("heading", {"text": "1. Signposting & Negotiating Trade-Offs"}),
            ("paragraph", {
                "text_en": "Clear B2 speaking guides the listener actively with **signposts** (*First, let's look at..., Turning to the second factor..., To sum up...*). In negotiations, frame concessions conditionally: *If you can extend the timeline by three days, we can include full accessibility testing.*",
                "text_vi": "Dùng ngôn ngữ dẫn đường giúp người nghe theo kịp lập luận dài; trong thương lượng, luôn đặt điều kiện hai chiều thay vì nhượng bộ một phía.",
            }),
            ("example", {"text": "I'd like to highlight two main trade-offs: first, upfront cost; second, long-term maintainability.", "translation_vi": "Tôi muốn nêu hai điểm đánh đổi chính: thứ nhất là chi phí ban đầu; thứ hai là khả năng bảo trì lâu dài.", "note": "Clear preview signpost."}),
            ("example", {"text": "Assuming we freeze new feature requests this week, we can commit to the Friday release.", "translation_vi": "Với điều kiện ta đóng băng yêu cầu tính năng mới tuần này, đội có thể cam kết ra mắt thứ Sáu.", "note": "Conditional negotiation frame ('Assuming...')."}),
            ("example", {"text": "That's a fair concern — to address it, we've built an automated rollback script.", "translation_vi": "Đó là băn khoăn rất hợp lý — để xử lý, chúng tôi đã chuẩn bị sẵn script hoàn tác tự động.", "note": "Defending a view constructively."}),
            ("common_errors", {"items": [
                {"wrong": "Nói dài không có tín hiệu chuyển ý khiến người nghe mất phương hướng", "correct": "Đánh dấu rành mạch từng luận điểm và tóm gọn kết luận cuối bài", "explanation": "Cấu trúc tốt tăng điểm Fluency & Coherence rõ rệt."},
            ]}),
            ("transfer_task", {"prompt": "Record a 90-second mini-presentation in Speaking Studio proposing one improvement at work/study with 2 signposted arguments and 1 counterargument addressed."}),
        ],
        "exercises": [
            {
                "code": "B2-SPE-001-EX01",
                "type": "single_choice",
                "title": "Practice: Conditional Negotiation",
                "instructions": "Select the most constructive negotiation move.",
                "questions": [
                    ("single_choice", "A stakeholder asks for an extra dashboard feature with no extra time. Best B2 negotiation phrasing:", {"options": [{"id": "a", "label": "Impossible."}, {"id": "b", "label": "We can definitely add that dashboard if we either move the deadline by four days or defer the CSV export to phase two."}, {"id": "c", "label": "Okay, maybe we'll work all night."}]}, {"correct_option": "b"}, 1.0, "Presents clear, realistic trade-off options professionally.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "B2-REA-001-L01",
        "topic_code": "B2-REA-001",
        "title": "Analyzing Arguments, Authorial Tone & Comparing Viewpoints",
        "summary": "Phân biệt sự kiện (fact), nhận định (opinion), hàm ý (implication) và đối chiếu hai quan điểm trái chiều trong bài báo/báo cáo.",
        "language_policy": "bilingual",
        "estimated_minutes": 18,
        "blocks": [
            ("heading", {"text": "1. Critical Reading Beyond Literal Summary"}),
            ("paragraph", {
                "text_en": "At B2, inspect **how** an author supports a claim: Is the statement a verifiable **fact**, a value **judgment**, or an **hedged inference**? Watch word connotation (*ambitious* vs. *reckless*, *frugal* vs. *stingy*) to detect tone.",
                "text_vi": "Đọc hiểu B2 đòi hỏi phát hiện giọng điệu tác giả (khách quan, hoài nghi, ủng hộ, mỉa mai nhẹ) qua cách chọn tính từ và động từ tường thuật (*claimed* vs. *demonstrated*).",
            }),
            ("example", {"text": "Fact: 'Retention rose by 18% over 6 months.' | Opinion: 'This proves the method is revolutionary.'", "translation_vi": "Tách dữ liệu đo được khỏi kết luận phóng đại.", "note": "Fact vs. Opinion."}),
            ("example", {"text": "The vendor **claimed** instant fluency, whereas independent reviewers **found** modest gains.", "translation_vi": "'claimed' hàm ý nghi ngờ tính xác thực; 'found' mang sắc thái khách quan có bằng chứng.", "note": "Reporting verb reveals stance."}),
            ("example", {"text": "Viewpoint A prioritizes speed to market; Viewpoint B prioritizes regulatory compliance.", "translation_vi": "So sánh trực diện trục ưu tiên của hai tác giả.", "note": "Cross-text synthesis."}),
            ("common_errors", {"items": [
                {"wrong": "Cho rằng từ 'claim' đồng nghĩa hoàn toàn với 'prove'", "correct": "'claim' = tuyên bố (chưa chắc đúng); 'prove/demonstrate' = chứng minh bằng bằng chứng", "explanation": "Sắc thái động từ tường thuật thường quyết định đáp án câu hỏi tone/attitude."},
            ]}),
            ("transfer_task", {"prompt": "Complete the B2 Reading task in Reading Workspace and identify one fact, one opinion, and the author's tone."}),
        ],
        "exercises": [
            {
                "code": "B2-REA-001-EX01",
                "type": "reading_comprehension",
                "title": "Practice: Detecting Authorial Tone",
                "instructions": "Analyze word choice to infer stance.",
                "questions": [
                    ("reading_comprehension", "In 'The startup **boasted** of a flawless rollout, yet users immediately encountered login outages', the verb 'boasted' signals:", {"options": [{"id": "a", "label": "Admiration"}, {"id": "b", "label": "Critical skepticism / irony"}, {"id": "c", "label": "Neutral reporting"}]}, {"correct_option": "b"}, 1.0, "'boasted' paired with 'yet... outages' signals critical skepticism.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "B2-WRI-001-L01",
        "topic_code": "B2-WRI-001",
        "title": "Argumentative Essays, Proposals, Hedging & Nominalisation",
        "summary": "Viết bài luận cân bằng (for/against) hoặc đề xuất công việc có luận cứ, hedging chuẩn mực và liên kết mạch lạc.",
        "language_policy": "bilingual",
        "estimated_minutes": 20,
        "blocks": [
            ("heading", {"text": "1. Building Balanced Arguments with Academic Hedging"}),
            ("paragraph", {
                "text_en": "Strong B2 essays and proposals avoid sweeping overgeneralizations (*everyone knows, always proves*) and instead use **hedging** (*tends to, suggests that, is likely to*) plus **nominalisation** (*implementing automated tests → the implementation of automated testing*) for concise, formal cohesion.",
                "text_vi": "Dùng **hedging** (giảm độ tuyệt đối hóa) giúp lập luận B2 sắc bén, đáng tin cậy và không dễ bị bác bỏ.",
            }),
            ("example", {"text": "Overstated: 'Remote work always reduces teamwork.' → Hedged: 'Fully remote arrangements **can sometimes** hinder spontaneous collaboration unless teams establish clear norms.'", "translation_vi": "Câu có hedging chính xác và thuyết phục hơn hẳn.", "note": "Hedging precision."}),
            ("example", {"text": "Paragraph flow: Claim → Evidence → Counter-perspective → Synthesis.", "translation_vi": "Cấu trúc đoạn nghị luận 4 nhịp chuẩn B2.", "note": "Organisation & Cohesion."}),
            ("example", {"text": "This proposal outlines three measures to reduce onboarding time without compromising code quality.", "translation_vi": "Câu mở đầu đề xuất (proposal) rõ ràng, định hướng kết quả.", "note": "Genre-appropriate opening."}),
            ("common_errors", {"items": [
                {"wrong": "Viết câu quá tuyệt đối: 'All employees hate meetings and never benefit from them.'", "correct": "Many employees find unstructured meetings unproductive, particularly when clear agendas are absent.", "explanation": "Tránh từ tuyệt đối vô căn cứ ('all', 'never', 'always') trong văn nghị luận."},
            ]}),
            ("transfer_task", {"prompt": "In Writing Workspace, write a 180-word for/against mini-essay on AI tools in language learning using at least two hedging expressions and one clear counterargument."}),
        ],
        "exercises": [
            {
                "code": "B2-WRI-001-EX01",
                "type": "single_choice",
                "title": "Practice: Hedging & Formal Cohesion",
                "instructions": "Select the best hedged academic/professional claim.",
                "questions": [
                    ("single_choice", "Which sentence shows appropriate B2 academic hedging?", {"options": [{"id": "a", "label": "Flashcards always guarantee fluency for everyone."}, {"id": "b", "label": "Spaced-repetition flashcards tend to strengthen vocabulary retention, particularly when paired with contextual practice."}, {"id": "c", "label": "Nobody learns anything from flashcards."}]}, {"correct_option": "b"}, 1.0, "'tend to' + qualifying condition ('particularly when...') avoids unsupported overgeneralization.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "B2-COM-001-L01",
        "topic_code": "B2-COM-001",
        "title": "Diplomacy, Constructive Criticism & Reading Implied Meaning",
        "summary": "Góp ý xây dựng giữ thể diện, xử lý cuộc họp căng thẳng và nhận diện lời từ chối gián tiếp trong giao tiếp quốc tế.",
        "language_policy": "bilingual",
        "estimated_minutes": 16,
        "blocks": [
            ("heading", {"text": "1. Decoding Indirectness & Delivering Diplomatic Feedback"}),
            ("paragraph", {
                "text_en": "In many international English workplaces, criticism or refusal is heavily cushioned: *'That's an interesting angle — let's park it for now'* often means *'We are not pursuing this.'* Likewise, effective B2 feedback targets **observable work artifacts**, not personal traits.",
                "text_vi": "Hiểu lớp nghĩa ẩn đằng sau câu nói lịch sự giúp bạn tránh hiểu lầm trong họp hành đa văn hóa.",
            }),
            ("example", {"text": "Diplomatic feedback: 'The introduction sets the context well; tightening Section 2 around measurable KPIs would make the recommendation even stronger.'", "translation_vi": "Ghi nhận điểm mạnh cụ thể + góp ý tập trung vào tài liệu, không công kích cá nhân.", "note": "Face-saving feedback."}),
            ("example", {"text": "Implied meaning: 'We'll definitely keep your proposal in mind for next year's cycle.' -> Polite deferral/no for this cycle.", "translation_vi": "Lời hoãn lịch sự, không phải đồng ý triển khai ngay.", "note": "Pragmatic decoding."}),
            ("example", {"text": "Could we step back for a minute and align on our core criteria before choosing Option A or B?", "translation_vi": "Câu điều phối giúp hạ nhiệt cuộc họp đang tranh cãi.", "note": "Meeting facilitation."}),
            ("common_errors", {"items": [
                {"wrong": "Hiểu nghĩa đen câu 'With respect, I think we should revisit this' là lời khen đồng thuận", "correct": "Nhận ra đây là tín hiệu bất đồng lịch sự nhưng kiên quyết", "explanation": "Đọc đúng ngữ dụng (pragmatics) quan trọng ngang đọc đúng ngữ pháp."},
            ]}),
            ("transfer_task", {"prompt": "Practice the B2 Communication scenario in Communication Studio: give diplomatic feedback on an over-complex project slide deck."}),
        ],
        "exercises": [
            {
                "code": "B2-COM-001-EX01",
                "type": "single_choice",
                "title": "Practice: Pragmatic Indirectness",
                "instructions": "Interpret the pragmatic intent behind a meeting remark.",
                "questions": [
                    ("single_choice", "In a UK/international business meeting, a director says: 'That's a very bold timeline — you might want to stress-test the QA assumptions.' What is the primary pragmatic message?", {"options": [{"id": "a", "label": "The timeline is completely safe."}, {"id": "b", "label": "The timeline looks unrealistic and needs revision/validation."}, {"id": "c", "label": "Cancel the project immediately."}]}, {"correct_option": "b"}, 1.0, "'very bold' + 'might want to stress-test' is diplomatic understatement signaling high schedule risk.", "U"),
                ],
            }
        ],
    },
]
