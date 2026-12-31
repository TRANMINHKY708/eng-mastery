"""Original B1 lessons (9 topics across all 8 domains). Language policy: bilingual."""

B1_LESSONS = [
    {
        "lesson_code": "B1-GRA-001-L01",
        "topic_code": "B1-GRA-001",
        "title": "Present Perfect Simple vs. Present Perfect Continuous",
        "summary": "Phân biệt trọng tâm kết quả/số lượng (Simple) vs. quá trình/thời lượng (Continuous), động từ trạng thái và for/since.",
        "language_policy": "bilingual",
        "estimated_minutes": 20,
        "blocks": [
            ("heading", {"text": "1. Result Focus vs. Ongoing Activity Focus"}),
            ("paragraph", {
                "text_en": "Both tenses bridge past and present, but **Present Perfect Simple** (`have/has + V3`) emphasizes completed results, quantities, or states, whereas **Present Perfect Continuous** (`have/has been + V-ing`) emphasizes ongoing activity, duration, or visible side effects.",
                "text_vi": "Present Perfect Simple nhấn mạnh **kết quả/số lượng hoàn thành** hoặc **trạng thái**; Present Perfect Continuous nhấn mạnh **quá trình liên tục và thời lượng**.",
            }),
            ("example", {"text": "I have written three reports this morning.", "translation_vi": "Sáng nay tôi đã viết xong ba bản báo cáo.", "note": "Completed quantity ('three reports') -> Simple."}),
            ("example", {"text": "I have been writing reports since 8 a.m.", "translation_vi": "Tôi đã ngồi viết báo cáo liên tục từ 8 giờ sáng.", "note": "Ongoing activity + starting point ('since 8 a.m.') -> Continuous."}),
            ("example", {"text": "She has known Minh for five years.", "translation_vi": "Cô ấy đã quen Minh năm năm rồi.", "note": "'know' is stative -> Simple only, NOT 'has been knowing'."}),
            ("common_errors", {"items": [
                {"wrong": "I have been knowing him since 2020.", "correct": "I have known him since 2020.", "explanation": "Stative verbs (know, believe, own, belong) avoid continuous forms."},
                {"wrong": "She has worked here since three years.", "correct": "She has worked here for three years.", "explanation": "Use 'for' + duration, 'since' + starting point."},
            ]}),
            ("transfer_task", {"prompt": "Write a 5-sentence work or study update combining 2 Present Perfect Simple sentences (completed outputs) and 2 Present Perfect Continuous sentences (ongoing effort)."}),
        ],
        "exercises": [
            {
                "code": "B1-GRA-001-EX01",
                "type": "fill_blank",
                "title": "Practice: Present Perfect Simple vs Continuous",
                "instructions": "Select or write the accurate aspect and preposition.",
                "questions": [
                    ("single_choice", "I ___ three emails already this morning.", {"options": [{"id": "a", "label": "have sent"}, {"id": "b", "label": "have been sending"}]}, {"correct_option": "a"}, 1.0, "Completed quantity ('three emails') -> Present Perfect Simple.", "U"),
                    ("fill_blank", "She has worked at this hospital ___ 2021.", {"placeholder": "for or since"}, {"accepted_answers": ["since"]}, 1.0, "Use 'since' before a starting year (2021).", "R"),
                    ("multi_select", "Select ALL stative verbs that normally avoid continuous aspect.", {"options": [{"id": "know", "label": "know"}, {"id": "run", "label": "run"}, {"id": "belong", "label": "belong"}, {"id": "write", "label": "write"}]}, {"correct_options": ["know", "belong"]}, 2.0, "'know' and 'belong' are stative verbs.", "U"),
                    ("error_correction", "Correct: 'He has been knowing Linh for ten years.'", {"placeholder": "Full corrected sentence"}, {"accepted_answers": ["He has known Linh for ten years."]}, 2.0, "Stative verb 'know' -> 'He has known Linh for ten years.'", "A"),
                ],
            }
        ],
    },
    {
        "lesson_code": "B1-GRA-002-L01",
        "topic_code": "B1-GRA-002",
        "title": "Second Conditional, Passive Voice & Reported Speech",
        "summary": "Diễn đạt giả định không thật ở hiện tại (If + V2, would + V), câu bị động thông dụng và tường thuật gián tiếp.",
        "language_policy": "bilingual",
        "estimated_minutes": 20,
        "blocks": [
            ("heading", {"text": "1. Expanding B1 Syntactic Range"}),
            ("paragraph", {
                "text_en": "Three core B1 structures elevate independent communication: **Second Conditional** (`If + Past Simple, would + V-base`) for unreal/hypothetical present or future situations; **Passive Voice** (`be + V3`) when the action or receiver matters more than the doer; and **Reported Speech** (tense backshift + pronoun/time adjustment).",
                "text_vi": "Lưu ý: trong Second Conditional, động từ 'be' trang trọng dùng **were** cho mọi ngôi (*If I were you*). Trong Reported Speech, mệnh đề câu hỏi gián tiếp giữ trật tự **chủ ngữ + động từ** (không đảo trợ động từ).",
            }),
            ("example", {"text": "If I had more free time, I would learn a third language.", "translation_vi": "Nếu tôi có thêm thời gian rảnh, tôi sẽ học thêm ngoại ngữ thứ ba.", "note": "Unreal present condition -> Past Simple in if-clause, 'would + V' in main clause."}),
            ("example", {"text": "The weekly report is reviewed every Friday afternoon.", "translation_vi": "Báo cáo tuần được rà soát mỗi chiều thứ Sáu.", "note": "Present Simple passive focuses on the process rather than who does it."}),
            ("example", {"text": "She asked me where I lived. (NOT 'where did I live')", "translation_vi": "Cô ấy hỏi tôi sống ở đâu.", "note": "Reported questions use statement word order (Subject + Verb)."}),
            ("common_errors", {"items": [
                {"wrong": "If I would have money, I would buy a house.", "correct": "If I had money, I would buy a house.", "explanation": "Never put 'would' inside the standard if-clause."},
                {"wrong": "He asked me where did I work.", "correct": "He asked me where I worked.", "explanation": "Reported questions drop 'do/did' and use normal statement word order."},
            ]}),
            ("transfer_task", {"prompt": "Write 1 second conditional giving advice ('If I were you...'), 1 passive sentence describing a workplace process, and 1 reported question."}),
        ],
        "exercises": [
            {
                "code": "B1-GRA-002-EX01",
                "type": "single_choice",
                "title": "Practice: 2nd Conditional, Passive & Reported Questions",
                "instructions": "Choose the grammatically accurate B1 structure.",
                "questions": [
                    ("single_choice", "If I ___ closer to the office, I would walk every morning.", {"options": [{"id": "a", "label": "lived"}, {"id": "b", "label": "would live"}, {"id": "c", "label": "live"}]}, {"correct_option": "a"}, 1.0, "Second conditional uses Past Simple ('lived') in the if-clause.", "U"),
                    ("single_choice", "He asked me what time ___.", {"options": [{"id": "a", "label": "did the train leave"}, {"id": "b", "label": "the train left"}, {"id": "c", "label": "does the train leave"}]}, {"correct_option": "b"}, 1.0, "Reported questions use statement word order + backshift ('the train left').", "U"),
                    ("fill_blank", "Passive: 'They publish the newsletter monthly.' -> The newsletter ___ published monthly.", {"placeholder": "auxiliary"}, {"accepted_answers": ["is"]}, 1.0, "Present Simple passive singular -> 'is published'.", "A"),
                ],
            }
        ],
    },
    {
        "lesson_code": "B1-VOC-001-L01",
        "topic_code": "B1-VOC-001",
        "title": "Workplace/Study Collocations & Productive Word Formation",
        "summary": "Xây dựng vốn từ theo họ từ (affixes) và collocation công sở/học thuật giúp diễn đạt tự nhiên, tránh lặp từ.",
        "language_policy": "bilingual",
        "estimated_minutes": 18,
        "blocks": [
            ("heading", {"text": "1. Growing Vocabulary Multiply via Word Families & Collocations"}),
            ("paragraph", {
                "text_en": "Knowing one root plus common affixes multiplies your vocabulary immediately: **decide (v) → decision (n) → decisive (adj) → decisively (adv)**. Pair nouns with their natural verbs: **meet a deadline, reach an agreement, raise an issue, conduct research**.",
                "text_vi": "Học theo họ từ (Word Family) giúp bạn linh hoạt chuyển đổi cấu trúc câu khi viết và nói ở trình độ B1.",
            }),
            ("example", {"text": "Our team worked overtime to **meet the deadline**.", "translation_vi": "Nhóm chúng tôi đã làm thêm giờ để kịp hạn chót.", "note": "Say 'meet a deadline', NOT 'catch a deadline'."}),
            ("example", {"text": "After two hours of discussion, both sides **reached an agreement**.", "translation_vi": "Sau hai giờ thảo luận, hai bên đã đạt được thỏa thuận.", "note": "Natural verb-noun collocation."}),
            ("example", {"text": "Her **suggestion** was practical, so we decided to **implement** it.", "translation_vi": "Đề xuất của cô ấy rất thực tế nên chúng tôi quyết định triển khai.", "note": "Word family: suggest (v) -> suggestion (n)."}),
            ("common_errors", {"items": [
                {"wrong": "We need to catch the deadline.", "correct": "We need to meet the deadline.", "explanation": "Natural English collocation is 'meet a deadline' (or 'miss a deadline')."},
                {"wrong": "I suggest you to check this file.", "correct": "I suggest checking this file. / I suggest that you check this file.", "explanation": "'suggest' does NOT take 'someone + to-V'."},
            ]}),
            ("transfer_task", {"prompt": "Use 'meet a deadline', 'raise an issue', and one noun derived from a verb (e.g. decision, improvement, suggestion) in a short workplace update."}),
        ],
        "exercises": [
            {
                "code": "B1-VOC-001-EX01",
                "type": "single_choice",
                "title": "Practice: Workplace Collocations & Word Forms",
                "instructions": "Select the natural collocation and correct word form.",
                "questions": [
                    ("single_choice", "We must stay focused if we want to ___ Friday's deadline.", {"options": [{"id": "a", "label": "meet"}, {"id": "b", "label": "do"}, {"id": "c", "label": "catch"}]}, {"correct_option": "a"}, 1.0, "'meet a deadline' is the standard workplace collocation.", "R"),
                    ("fill_blank", "Write the noun form of the verb 'decide': We need to make a quick ___.", {"placeholder": "noun"}, {"accepted_answers": ["decision"]}, 1.0, "decide (v) -> decision (n).", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "B1-PRO-001-L01",
        "topic_code": "B1-PRO-001",
        "title": "Weak Forms, Consonant-to-Vowel Linking & Thought Groups",
        "summary": "Hiểu và nói tự nhiên hơn nhờ dạng yếu của từ chức năng (to, for, of, can) và nối âm phụ âm–nguyên âm.",
        "language_policy": "bilingual",
        "estimated_minutes": 16,
        "blocks": [
            ("heading", {"text": "1. Why Native Speech Sounds Fast: Weak Forms & Linking"}),
            ("paragraph", {
                "text_en": "In connected speech, **content words** (nouns, main verbs, adjectives) carry stress, while **function words** (*to, for, of, can, was, and*) reduce to weak forms with schwa /ə/. When a word ends in a consonant and the next begins with a vowel, they link smoothly: *pick it up* → /pɪkɪtʌp/.",
                "text_vi": "Nắm được weak forms và nối âm không chỉ giúp bạn nói trôi chảy hơn mà đặc biệt giúp **nghe hiểu tốc độ tự nhiên** tốt hơn rõ rệt.",
            }),
            ("example", {"text": "A cup **of** tea → /ə kʌp əv tiː/ ('of' weakens to /əv/)", "translation_vi": "Từ 'of' không đọc nặng là /ɒf/ mà lướt nhẹ /əv/.", "note": "Weak form creates natural rhythm."}),
            ("example", {"text": "Check **it out** → /tʃe-kɪ-taʊt/", "translation_vi": "Phụ âm cuối /k/ và /t/ nối mượt sang nguyên âm đứng sau.", "note": "Consonant-to-vowel (C-V) linking."}),
            ("example", {"text": "I **can** /kən/ help you tomorrow, | **if** you need a hand.", "translation_vi": "Ngắt nghỉ theo cụm ý (thought groups) thay vì đọc đều từng chữ.", "note": "Dấu | biểu thị nhịp nghỉ tự nhiên giữa hai cụm ý."}),
            ("common_errors", {"items": [
                {"wrong": "Nhấn mạnh đều mọi từ chức năng (TO, FOR, OF, CAN) làm câu bị cứng", "correct": "Nhấn vào từ mang nội dung chính và lướt nhẹ từ chức năng", "explanation": "Nhịp điệu nhấn – lướt là chìa khóa của sự dễ nghe trong tiếng Anh."},
            ]}),
            ("transfer_task", {"prompt": "Read aloud 3 times focusing on C-V linking and weak 'of/to': 'I'd like a cup of tea and a chance to talk it over.'"}),
        ],
        "exercises": [
            {
                "code": "B1-PRO-001-EX01",
                "type": "single_choice",
                "title": "Practice: Connected Speech Awareness",
                "instructions": "Identify how connected speech operates in natural English.",
                "questions": [
                    ("single_choice", "In normal unstressed speech ('I can help you'), the weak form of 'can' is typically pronounced:", {"options": [{"id": "a", "label": "/kən/"}, {"id": "b", "label": "/kɑːnt/"}, {"id": "c", "label": "/keɪn/"}]}, {"correct_option": "a"}, 1.0, "Unstressed 'can' reduces to /kən/; stressed 'can't' keeps a full vowel.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "B1-LIS-001-L01",
        "topic_code": "B1-LIS-001",
        "title": "Listening to Interviews: Main Ideas, Details & Speaker Attitude",
        "summary": "Tách ý chính khỏi ví dụ minh họa và suy luận thái độ người nói qua từ đệm và ngữ điệu trong phỏng vấn/talk ngắn.",
        "language_policy": "bilingual",
        "estimated_minutes": 16,
        "blocks": [
            ("heading", {"text": "1. Inferring Speaker Attitude & Separating Claim from Example"}),
            ("paragraph", {
                "text_en": "In B1 interviews and podcasts, speakers rarely say 'My attitude is cautious.' Instead, listen for **attitude cues** (*to be honest, surprisingly, unfortunately, on the one hand...*) and **example markers** (*for instance, take ... for example*).",
                "text_vi": "Khi nghe bài phỏng vấn dài hơn, hãy ghi chú theo 2 cột: **Luận điểm chính (Main point)** và **Ví dụ/Bằng chứng (Support)**.",
            }),
            ("example", {"text": "To be honest, the new commute is longer, though the flexible hours make up for it.", "translation_vi": "Thành thật mà nói, quãng đường đi làm mới xa hơn, nhưng giờ giấc linh hoạt bù lại được.", "note": "Attitude: balanced / overall positive despite a drawback."}),
            ("example", {"text": "Remote work saves time; for instance, I gained an extra hour each morning to exercise.", "translation_vi": "Làm từ xa tiết kiệm thời gian; ví dụ tôi có thêm một tiếng mỗi sáng để tập thể dục.", "note": "'for instance' signals a supporting example, not the main thesis."}),
            ("example", {"text": "Surprisingly, our smallest pilot group achieved the highest retention rate.", "translation_vi": "Đáng ngạc nhiên là nhóm thí điểm nhỏ nhất lại đạt tỷ lệ nhớ cao nhất.", "note": "Adverb 'Surprisingly' reveals the speaker's reaction immediately."}),
            ("common_errors", {"items": [
                {"wrong": "Nhầm ví dụ phụ (example) thành ý chính toàn bài (main idea)", "correct": "Hỏi: câu này đang chứng minh cho luận điểm lớn hơn nào?", "explanation": "Luôn liên kết ví dụ về lại luận điểm chung của người nói."},
            ]}),
            ("transfer_task", {"prompt": "Complete the B1 Listening task in Listening Studio and note down two attitude markers before checking the transcript."}),
        ],
        "exercises": [
            {
                "code": "B1-LIS-001-EX01",
                "type": "single_choice",
                "title": "Practice: Inferring Attitude",
                "instructions": "Identify the speaker's overall attitude.",
                "questions": [
                    ("single_choice", "Speaker says: 'The design looks sleek, yet I'm not convinced it will hold up under heavy daily use.' Their attitude is:", {"options": [{"id": "a", "label": "Fully enthusiastic"}, {"id": "b", "label": "Cautious / skeptical"}, {"id": "c", "label": "Indifferent"}]}, {"correct_option": "b"}, 1.0, "'yet I'm not convinced...' expresses polite skepticism/caution.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "B1-SPE-001-L01",
        "topic_code": "B1-SPE-001",
        "title": "Justifying Opinions, Clarification & Conversational Repair",
        "summary": "Trình bày và bảo vệ quan điểm bằng 2 lý do mạch lạc, đồng thời xử lý trôi chảy khi nghe nhầm hoặc bí từ.",
        "language_policy": "bilingual",
        "estimated_minutes": 16,
        "blocks": [
            ("heading", {"text": "1. The P-R-E Frame & Repair Strategies"}),
            ("paragraph", {
                "text_en": "Structure B1 opinion turns with **Point → Reason → Example (P-R-E)**. When communication breaks down, use **clarification & repair** (*Do you mean...?, What I'm trying to say is..., Let me put that another way*) instead of freezing.",
                "text_vi": "Người nói tốt ở B1 không phải người không bao giờ vấp, mà là người biết **sửa diễn đạt mượt mà (repair)** và kiểm tra xem đối phương đã hiểu đúng chưa.",
            }),
            ("example", {"text": "In my view, daily 20-minute study works better than weekend cramming because consistency builds retention. For example, reviewing five words each morning sticks far better.", "translation_vi": "Theo tôi, học 20 phút mỗi ngày hiệu quả hơn nhồi cuối tuần vì sự đều đặn giúp nhớ lâu.", "note": "Clear P-R-E structure."}),
            ("example", {"text": "Just to make sure I followed you — are you suggesting we postpone the launch by a week?", "translation_vi": "Để chắc chắn tôi hiểu đúng ý bạn — có phải bạn đề xuất lùi lịch ra mắt một tuần không?", "note": "Polite clarification check."}),
            ("example", {"text": "What I meant to say was that we need clearer milestones, not fewer features.", "translation_vi": "Ý tôi muốn nói là chúng ta cần các mốc rõ ràng hơn, chứ không phải cắt giảm tính năng.", "note": "Self-repair frame."}),
            ("common_errors", {"items": [
                {"wrong": "Im lặng kéo dài khi quên 1 từ cụ thể", "correct": "Diễn giải vòng (paraphrase): 'It's the tool you use to...' hoặc 'Let me rephrase that...'", "explanation": "Paraphrasing là kỹ năng cốt lõi của CEFR B1 Speaking."},
            ]}),
            ("transfer_task", {"prompt": "Record a 60-second response in Speaking Studio (SPE-B1-001) using the P-R-E structure to explain your study habit and one planned improvement."}),
        ],
        "exercises": [
            {
                "code": "B1-SPE-001-EX01",
                "type": "single_choice",
                "title": "Practice: Conversational Repair",
                "instructions": "Select the most effective clarification phrase.",
                "questions": [
                    ("single_choice", "You didn't fully catch a colleague's deadline requirement. Best B1 response:", {"options": [{"id": "a", "label": "What?"}, {"id": "b", "label": "Sorry, could I double-check whether you need the draft by Tuesday or Thursday?"}, {"id": "c", "label": "Speak better."}]}, {"correct_option": "b"}, 1.0, "Specific confirmation questions prevent misunderstanding professionally.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "B1-REA-001-L01",
        "topic_code": "B1-REA-001",
        "title": "Skimming, Scanning & Tracking Cohesion Across Paragraphs",
        "summary": "Đọc lướt lấy ý chính (skimming), quét chi tiết (scanning) và lần theo đại từ thay thế/từ nối giữa các đoạn.",
        "language_policy": "bilingual",
        "estimated_minutes": 16,
        "blocks": [
            ("heading", {"text": "1. Reading Multi-Paragraph Factual Texts Efficiently"}),
            ("paragraph", {
                "text_en": "Skim the **title, first sentence of each paragraph (topic sentences), and conclusion** to map the text's structure in 30 seconds. Then track **cohesive references** (*this approach, they, such errors, consequently*) back to their exact antecedent.",
                "text_vi": "Nhiều câu hỏi đọc hiểu B1 kiểm tra xem từ *it / they / this / such* đang thay thế cho cụm danh từ nào ở câu trước.",
            }),
            ("example", {"text": "Passive re-reading creates familiarity. **This feeling** often tricks learners into stopping too early.", "translation_vi": "Đọc lại thụ động tạo cảm giác quen mắt. **Cảm giác này** thường đánh lừa người học dừng quá sớm.", "note": "'This feeling' refers back to 'familiarity'."}),
            ("example", {"text": "Although initial tests were promising, **however** was omitted because 'although' already marks contrast.", "translation_vi": "Chú ý từ nối tương phản (*although, whereas, nevertheless*) đánh dấu bước ngoặt lập luận.", "note": "Signpost words reveal logical relationships."}),
            ("example", {"text": "Topic sentence check: 'Even small mistakes during retrieval help strengthen memory.' -> Paragraph focus = value of corrective feedback.", "translation_vi": "Câu chủ đề đầu đoạn tóm gọn trọng tâm cả đoạn.", "note": "Skimming topic sentences maps the whole article rapidly."}),
            ("common_errors", {"items": [
                {"wrong": "Đoán đại từ 'they/this' chỉ bằng nghĩa chung mà không kiểm tra câu liền trước", "correct": "Thay cụm danh từ ứng viên vào chỗ đại từ để kiểm tra tính hợp lý ngữ nghĩa và số ít/nhiều", "explanation": "Kiểm chứng trực tiếp giúp tránh bẫy câu hỏi quy chiếu."},
            ]}),
            ("transfer_task", {"prompt": "Open Reading Workspace and complete REA-B1-001 ('Why Spaced Retrieval Beats Passive Re-Reading')."}),
        ],
        "exercises": [
            {
                "code": "B1-REA-001-EX01",
                "type": "reading_comprehension",
                "title": "Practice: Cohesive Reference",
                "instructions": "Identify the exact antecedent.",
                "questions": [
                    ("reading_comprehension", "In 'Learners often highlight whole pages, yet **this habit** rarely improves recall', what does 'this habit' refer to?", {"options": [{"id": "a", "label": "Improving recall"}, {"id": "b", "label": "Highlighting whole pages"}, {"id": "c", "label": "Reading short summaries"}]}, {"correct_option": "b"}, 1.0, "'this habit' refers directly back to the action 'highlight whole pages'.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "B1-WRI-001-L01",
        "topic_code": "B1-WRI-001",
        "title": "Coherent Opinion Paragraphs & Semi-Formal Workplace Emails",
        "summary": "Tổ chức đoạn văn chuẩn (Topic sentence → Support → Example → Concluding line) và điều chỉnh văn phong email công việc.",
        "language_policy": "bilingual",
        "estimated_minutes": 18,
        "blocks": [
            ("heading", {"text": "1. Paragraph Architecture & Register Shift"}),
            ("paragraph", {
                "text_en": "Every B1 paragraph should develop **one central idea**: start with a clear **topic sentence**, back it up with **explanation and a concrete example**, and connect ideas with linkers (*furthermore, as a result, on the other hand*). In workplace emails, match formality to your reader.",
                "text_vi": "Đừng viết một đoạn văn ôm đồm 3 chủ đề rời rạc. Mỗi đoạn tập trung 1 ý rõ ràng và luôn rà lại 6 tiêu chí rubric trước khi nộp.",
            }),
            ("example", {"text": "Subject: Proposal to Move Thursday's Review to Friday Morning", "translation_vi": "Tiêu đề email công việc nên ngắn gọn và nêu ngay hành động/chủ đề.", "note": "Avoid vague subjects like 'Hi' or 'Meeting'."}),
            ("example", {"text": "Dear Minh, I'm writing to ask whether we could reschedule Thursday's review to Friday morning, as our QA report will be ready late Thursday.", "translation_vi": "Mở đầu thẳng vào mục đích kèm lý do ngắn gọn, lịch sự.", "note": "Semi-formal workplace register."}),
            ("example", {"text": "Would 9:30 a.m. or 10:30 a.m. work on your end? Please let me know what suits you best. Best regards, Hoa", "translation_vi": "Đưa 2 lựa chọn cụ thể để người nhận dễ phản hồi.", "note": "Actionable closing."}),
            ("common_errors", {"items": [
                {"wrong": "Gửi email công việc không có dòng Subject rõ ràng hoặc viết tắt kiểu tin nhắn ('pls', 'thx', 'u')", "correct": "Dùng đầy đủ 'please', 'thank you', câu hoàn chỉnh và tiêu đề cụ thể", "explanation": "Giữ văn phong chuyên nghiệp phù hợp người nhận."},
            ]}),
            ("transfer_task", {"prompt": "Go to Writing Workspace (WRI-B1-001), draft the schedule-change email, self-assess with the 6-criterion rubric, submit, and write Revision #1."}),
        ],
        "exercises": [
            {
                "code": "B1-WRI-001-EX01",
                "type": "single_choice",
                "title": "Practice: Workplace Email Clarity",
                "instructions": "Evaluate email subject lines and linkers.",
                "questions": [
                    ("single_choice", "Which subject line is most effective for a workplace rescheduling email?", {"options": [{"id": "a", "label": "Urgent!!!"}, {"id": "b", "label": "Request to Reschedule Thursday Team Review"}, {"id": "c", "label": "Hello"}]}, {"correct_option": "b"}, 1.0, "Specific, neutral, and immediately informative.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "B1-COM-001-L01",
        "topic_code": "B1-COM-001",
        "title": "Tactful Disagreement, Polite Complaints & Register Shifting",
        "summary": "Diễn đạt ý kiến trái chiều khéo léo bằng cách làm mềm (hedging) và điều chỉnh độ trang trọng theo đối tượng.",
        "language_policy": "bilingual",
        "estimated_minutes": 15,
        "blocks": [
            ("heading", {"text": "1. Softening Disagreement in Collaborative Settings"}),
            ("paragraph", {
                "text_en": "Grammatically correct English can still cause friction if the tone is too blunt. Use **acknowledgment + soft contrast + constructive alternative** (*I see your point; at the same time, could we...*) when disagreeing or raising a concern.",
                "text_vi": "Trong môi trường làm việc quốc tế, nói thẳng 'You are wrong' gây căng thẳng. Kỹ thuật **công nhận thiện chí + nêu rủi ro khách quan + đề xuất phương án** giúp ý kiến của bạn được lắng nghe tốt hơn.",
            }),
            ("example", {"text": "I see why releasing early is tempting; however, skipping QA could cause avoidable bugs for users.", "translation_vi": "Tôi hiểu vì sao ra mắt sớm rất hấp dẫn; tuy nhiên bỏ qua QA có thể gây lỗi đáng tiếc cho người dùng.", "note": "Focuses on shared goal (user quality), not personal criticism."}),
            ("example", {"text": "I'm afraid there seems to be a slight billing error on invoice #402. Could you take a look when you have a moment?", "translation_vi": "E rằng hóa đơn #402 có chút nhầm lẫn. Bạn xem giúp mình khi tiện nhé?", "note": "'I'm afraid...' and 'seems to be' soften a complaint."}),
            ("example", {"text": "Friend: 'Wanna grab lunch?' | Manager: 'Would you be available for a quick sync at 2 p.m.?'", "translation_vi": "Cùng mục đích hẹn gặp nhưng register khác nhau hoàn toàn theo quan hệ.", "note": "Register awareness."}),
            ("common_errors", {"items": [
                {"wrong": "That's a bad idea. You are wrong.", "correct": "I understand the goal, though I have a concern about the timeline. Could we consider...?", "explanation": "Preserve professional face while still expressing your point clearly."},
            ]}),
            ("transfer_task", {"prompt": "Complete Communication Scenario COM-B1-001 ('Tactfully Disagreeing in a Project Meeting') and compare your tone with the alternative registers."}),
        ],
        "exercises": [
            {
                "code": "B1-COM-001-EX01",
                "type": "single_choice",
                "title": "Practice: Tactful Workplace Communication",
                "instructions": "Select the most constructive and tactful response.",
                "questions": [
                    ("single_choice", "You notice a teammate's chart uses last quarter's numbers before a client call. Best phrasing:", {"options": [{"id": "a", "label": "You made a huge mistake here."}, {"id": "b", "label": "Quick heads-up — I think Slide 4 might still have last quarter's figures. Shall we update it before the call?"}, {"id": "c", "label": "This slide is completely wrong."}]}, {"correct_option": "b"}, 1.0, "Collaborative ('Shall we update...'), hedged ('might still have'), and solution-focused.", "U"),
                ],
            }
        ],
    },
]
