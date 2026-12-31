"""Original A2 lessons (9 topics across all 8 domains). Language policy: bilingual."""

A2_LESSONS = [
    {
        "lesson_code": "A2-GRA-001-L01",
        "topic_code": "A2-GRA-001",
        "title": "Past Simple, Past Continuous & Present Perfect Introduction",
        "summary": "Phân biệt hành động đã chấm dứt ở quá khứ (Past Simple), hành động đang diễn ra trong quá khứ (Past Continuous) và trải nghiệm sống (Present Perfect).",
        "language_policy": "bilingual",
        "estimated_minutes": 18,
        "blocks": [
            ("heading", {"text": "1. Three Ways to Talk About the Past"}),
            ("paragraph", {
                "text_vi": "Dùng **Past Simple** khi có mốc thời gian quá khứ đã kết thúc (*yesterday, last year, in 2022*). Dùng **Past Continuous** (`was/were + V-ing`) làm nền cho hành động khác cắt ngang. Dùng **Present Perfect** (`have/has + V3`) cho trải nghiệm đời người (*ever, never*) mà **không nêu mốc thời gian quá khứ cụ thể**.",
                "text_en": "Use Past Simple for finished past time, Past Continuous for interrupted background actions, and Present Perfect for life experiences without a specific past timestamp.",
            }),
            ("table", {
                "headers": ["Tense", "Structure", "Key Use", "Example"],
                "rows": [
                    ["Past Simple", "V-ed / V2 (did + V)", "Finished time (yesterday, in 2023)", "I visited Hoi An in 2023."],
                    ["Past Continuous", "was/were + V-ing", "Action in progress in the past", "I was walking when it started to rain."],
                    ["Present Perfect", "have/has + V3", "Life experience / unfinished time", "I have visited Hoi An twice."],
                ],
            }),
            ("example", {"text": "I was cooking dinner when the lights went out.", "translation_vi": "Tôi đang nấu bữa tối thì đèn tắt.", "note": "Hành động nền (was cooking) bị hành động ngắn cắt ngang (went out)."}),
            ("example", {"text": "Have you ever tried Vietnamese egg coffee? — Yes, I tried it last month.", "translation_vi": "Bạn từng thử cà phê trứng chưa? — Rồi, mình đã thử tháng trước.", "note": "Hỏi trải nghiệm dùng Present Perfect; nêu rõ 'last month' chuyển về Past Simple."}),
            ("example", {"text": "She didn't go to the meeting yesterday.", "translation_vi": "Hôm qua cô ấy không đi họp.", "note": "Sau 'didn't', động từ 'go' giữ nguyên mẫu."}),
            ("common_errors", {"items": [
                {"wrong": "I have visited Da Lat yesterday.", "correct": "I visited Da Lat yesterday.", "explanation": "Có mốc thời gian đã chấm dứt ('yesterday') -> dùng Past Simple, không dùng Present Perfect."},
                {"wrong": "Did you went there?", "correct": "Did you go there?", "explanation": "Sau trợ động từ 'Did', động từ chính luôn ở dạng nguyên mẫu."},
            ]}),
            ("transfer_task", {"prompt": "Write 3 sentences: one about what you did last weekend (Past Simple), one interrupted action (was/were + V-ing when...), and one travel/food experience (I have never / I have tried...)."}),
        ],
        "exercises": [
            {
                "code": "A2-GRA-001-EX01",
                "type": "fill_blank",
                "title": "Practice: Past Simple, Continuous & Present Perfect",
                "instructions": "Choose the accurate past/perfect tense for each time reference.",
                "questions": [
                    ("single_choice", "I ___ to Singapore in 2024.", {"options": [{"id": "a", "label": "have gone"}, {"id": "b", "label": "went"}, {"id": "c", "label": "was going"}]}, {"correct_option": "b"}, 1.0, "'in 2024' is a finished past time -> Past Simple ('went').", "U"),
                    ("single_choice", "While we ___ for the bus, it started to rain.", {"options": [{"id": "a", "label": "waited"}, {"id": "b", "label": "were waiting"}, {"id": "c", "label": "have waited"}]}, {"correct_option": "b"}, 1.0, "Background action in progress -> Past Continuous ('were waiting').", "U"),
                    ("fill_blank", "Have you ever ___ (eat) pho in Hanoi?", {"placeholder": "past participle"}, {"accepted_answers": ["eaten"]}, 1.0, "Present Perfect uses past participle V3: eat -> ate -> eaten.", "R"),
                ],
            }
        ],
    },
    {
        "lesson_code": "A2-GRA-002-L01",
        "topic_code": "A2-GRA-002",
        "title": "Future Forms (will / going to / Present Continuous) & Core Modals",
        "summary": "Chọn đúng will, be going to, Present Continuous cho tương lai và dùng should/must/have to/might.",
        "language_policy": "bilingual",
        "estimated_minutes": 18,
        "blocks": [
            ("heading", {"text": "1. Choosing Future Forms & Everyday Modals"}),
            ("paragraph", {
                "text_en": "Use **will** for spontaneous decisions/promises, **be going to** for prior intentions/predictions with evidence, and **Present Continuous** for fixed scheduled arrangements. For advice, obligation, and possibility, use **should**, **must / have to**, and **might**.",
                "text_vi": "**will** = quyết định tức thời/lời hứa; **be going to** = dự định đã có từ trước; **Present Continuous** = lịch hẹn đã chốt. Động từ khuyết thiếu (**should/must/might**) luôn theo sau bởi động từ nguyên mẫu không 'to'.",
            }),
            ("example", {"text": "Oh, the bag looks heavy — I'll help you carry it.", "translation_vi": "Ồ túi nặng quá — để mình xách giúp bạn.", "note": "Quyết định tức thời ngay lúc nói -> will."}),
            ("example", {"text": "We are meeting the client at 10 a.m. tomorrow.", "translation_vi": "Ngày mai lúc 10 giờ sáng chúng tôi có hẹn gặp khách hàng.", "note": "Lịch hẹn đã chốt thời gian cụ thể -> Present Continuous."}),
            ("example", {"text": "You should back up your notes; it might rain later so bring an umbrella.", "translation_vi": "Bạn nên sao lưu ghi chú; lát nữa trời có thể mưa nên mang ô nhé.", "note": "should = lời khuyên; might = khả năng có thể xảy ra."}),
            ("common_errors", {"items": [
                {"wrong": "You should to rest more.", "correct": "You should rest more.", "explanation": "Không dùng 'to' sau should/must/might/can."},
                {"wrong": "You mustn't come if you are busy. (ý muốn nói 'không cần')", "correct": "You don't have to come if you are busy.", "explanation": "'mustn't' nghĩa là CẤM; 'don't have to' mới nghĩa là không bắt buộc."},
            ]}),
            ("transfer_task", {"prompt": "Write 3 future sentences (1 spontaneous offer, 1 personal plan with 'going to', 1 fixed arrangement) plus 1 piece of advice with 'should'."}),
        ],
        "exercises": [
            {
                "code": "A2-GRA-002-EX01",
                "type": "single_choice",
                "title": "Practice: Future Forms & Modals",
                "instructions": "Select the option that matches the speaker's exact meaning.",
                "questions": [
                    ("single_choice", "Entry is free, so you ___ pay anything.", {"options": [{"id": "a", "label": "mustn't"}, {"id": "b", "label": "don't have to"}, {"id": "c", "label": "shouldn't to"}]}, {"correct_option": "b"}, 1.0, "'don't have to' expresses lack of necessity (không cần thiết); 'mustn't' means prohibition.", "U"),
                    ("single_choice", "Look at those dark clouds! It ___ rain soon.", {"options": [{"id": "a", "label": "is going to"}, {"id": "b", "label": "rains"}, {"id": "c", "label": "is raining yesterday"}]}, {"correct_option": "a"}, 1.0, "Prediction based on present visual evidence -> 'be going to'.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "A2-VOC-001-L01",
        "topic_code": "A2-VOC-001",
        "title": "Travel, Health, Services & Everyday Phrasal Verbs",
        "summary": "Mở rộng từ vựng du lịch, sức khỏe, dịch vụ và 10 cụm động từ (phrasal verbs) gặp hằng ngày.",
        "language_policy": "bilingual",
        "estimated_minutes": 16,
        "blocks": [
            ("heading", {"text": "1. Everyday Collocations & High-Frequency Phrasal Verbs"}),
            ("paragraph", {
                "text_en": "At A2, move beyond isolated nouns into high-frequency chunks: **book a ticket, catch a train, make an appointment, look for, pick up, find out, check in**.",
                "text_vi": "Cụm động từ (phrasal verbs) mang nghĩa mới so với động từ gốc — cần học kèm ngữ cảnh ví dụ.",
            }),
            ("example", {"text": "Please check in two hours before your flight.", "translation_vi": "Vui lòng làm thủ tục hai tiếng trước chuyến bay.", "note": "check in = làm thủ tục nhận phòng/lên máy bay."}),
            ("example", {"text": "I need to make an appointment with the dentist.", "translation_vi": "Tôi cần đặt lịch hẹn với nha sĩ.", "note": "Collocation chuẩn: make an appointment (không dùng 'do')."}),
            ("example", {"text": "Could you pick me up from the station at 7?", "translation_vi": "Bạn đón mình ở nhà ga lúc 7 giờ được không?", "note": "pick someone up = đón ai đó."}),
            ("common_errors", {"items": [
                {"wrong": "I want to do an appointment.", "correct": "I want to make an appointment.", "explanation": "Luôn dùng 'make an appointment'."},
            ]}),
            ("transfer_task", {"prompt": "Write a 4-sentence mini-story about a trip using 'book a ticket', 'check in', 'pick up', and 'find out'."}),
        ],
        "exercises": [
            {
                "code": "A2-VOC-001-EX01",
                "type": "matching",
                "title": "Practice: Everyday Phrasal Verbs",
                "instructions": "Match each phrasal verb with its meaning.",
                "questions": [
                    ("matching", "Match phrasal verb -> meaning:", {"left": ["find out", "pick up", "look for"], "right": ["discover information", "collect someone/something", "try to find"]}, {"pairs": {"find out": "discover information", "pick up": "collect someone/something", "look for": "try to find"}}, 2.0, "High-frequency A2 phrasal verbs.", "R"),
                ],
            }
        ],
    },
    {
        "lesson_code": "A2-PRO-001-L01",
        "topic_code": "A2-PRO-001",
        "title": "IPA Essentials, Schwa /ə/ & Consonant Clusters",
        "summary": "Đọc phiên âm IPA cơ bản, làm chủ âm trung tâm schwa /ə/ và tránh chèn nguyên âm vào cụm phụ âm.",
        "language_policy": "bilingual",
        "estimated_minutes": 15,
        "blocks": [
            ("heading", {"text": "1. The Most Common Sound in English: Schwa /ə/"}),
            ("paragraph", {
                "text_en": "English is stress-timed: stressed syllables are longer and clearer, while unstressed syllables often reduce to the relaxed central vowel **schwa /ə/** (*about* /əˈbaʊt/, *teacher* /ˈtiːtʃər/). Also keep consonant clusters (*str-*, *-st*, *-kt*) tight without inserting extra vowels.",
                "text_vi": "Âm **schwa /ə/** là âm phổ biến nhất tiếng Anh — phát ra rất nhẹ và ngắn ở âm tiết không nhấn. Đồng thời chú ý cụm phụ âm như *street, desk, next* không chèn thêm âm 'ơ'.",
            }),
            ("example", {"text": "a-BOUT /əˈbaʊt/ — BA-na-na /bəˈnɑːnə/ — TEA-cher /ˈtiːtʃər/", "translation_vi": "Các âm tiết không nhấn đều thu về /ə/ nhẹ.", "note": "Dấu ˈ trong IPA đứng NGAY TRƯỚC âm tiết được nhấn trọng âm."}),
            ("example", {"text": "street /striːt/ — spring /sprɪŋ/ — next /nekst/", "translation_vi": "Cụm phụ âm đọc liền mạch, không đọc 'sờ-trít'.", "note": "Luyện tách nhẹ /s/ rồi nối mượt sang /tr/."}),
            ("example", {"text": "PRE-sent (noun: món quà) vs. pre-SENT (verb: trình bày)", "translation_vi": "Đổi trọng âm làm thay đổi từ loại và nghĩa.", "note": "Luôn tra IPA khi gặp từ 2 âm tiết trở lên."}),
            ("common_errors", {"items": [
                {"wrong": "Đọc 'student' thành 'sờ-tiu-đừn'", "correct": "/ˈstjuːdənt/ hoặc /ˈstuːdənt/", "explanation": "Tránh chèn nguyên âm giữa /s/ và /t/."},
            ]}),
            ("transfer_task", {"prompt": "Look up 3 two-syllable words in the Vocabulary Dictionary, note the stress mark ˈ and schwa /ə/, and read them aloud."}),
        ],
        "exercises": [
            {
                "code": "A2-PRO-001-EX01",
                "type": "single_choice",
                "title": "Practice: IPA Stress & Schwa",
                "instructions": "Check your understanding of dictionary IPA notation.",
                "questions": [
                    ("single_choice", "In IPA /əˈbaʊt/, which syllable is stressed?", {"options": [{"id": "1", "label": "First syllable (ə)"}, {"id": "2", "label": "Second syllable (baʊt)"}]}, {"correct_option": "2"}, 1.0, "The stress mark ˈ precedes the stressed syllable.", "R"),
                ],
            }
        ],
    },
    {
        "lesson_code": "A2-LIS-001-L01",
        "topic_code": "A2-LIS-001",
        "title": "Listening to Directions, Announcements & Short Narratives",
        "summary": "Nghe chỉ đường nhiều bước, thông báo nhà ga/sân bay và nhận biết trình tự câu chuyện ngắn.",
        "language_policy": "bilingual",
        "estimated_minutes": 14,
        "blocks": [
            ("heading", {"text": "1. Tracking Sequence Markers in Spoken English"}),
            ("paragraph", {
                "text_en": "In directions and announcements, listen for **sequence markers** (*first, then, after that, finally*) and **correction signals** (*actually, sorry, I mean, changed to*).",
                "text_vi": "Trong thông báo thực tế, thông tin hay thay đổi ở vế sau (ví dụ: cổng lên máy bay đổi từ Gate 4 sang Gate 9) — hãy chú ý từ tín hiệu chuyển hướng.",
            }),
            ("example", {"text": "Go straight for two blocks, then turn left at the traffic lights.", "translation_vi": "Đi thẳng hai dãy nhà rồi rẽ trái ở đèn giao thông.", "note": "Vẽ sơ đồ nháp trong đầu theo từng mốc."}),
            ("example", {"text": "Attention passengers: Flight VN210 to Da Nang has moved from Gate 4 to Gate 9.", "translation_vi": "Chú ý hành khách: Chuyến bay VN210 đi Đà Nẵng đã chuyển từ Cổng 4 sang Cổng 9.", "note": "Đáp án đúng là thông tin cập nhật mới (Gate 9)."}),
            ("example", {"text": "First we missed the bus, but luckily a friend gave us a ride.", "translation_vi": "Đầu tiên chúng tôi lỡ xe buýt, nhưng may mắn một người bạn cho đi nhờ.", "note": "'but luckily' báo hiệu kết cục tích cực."}),
            ("common_errors", {"items": [
                {"wrong": "Chọn ngay con số đầu tiên nghe thấy mà bỏ qua phần đính chính phía sau", "correct": "Nghe trọn câu để kiểm tra xem có thay đổi ('moved to', 'actually') không", "explanation": "Đây là bẫy phổ biến nhất trong bài nghe giao dịch và thông báo."},
            ]}),
            ("transfer_task", {"prompt": "Practice the A2 Listening task in Listening Studio and write down the sequence of directions before revealing the transcript."}),
        ],
        "exercises": [
            {
                "code": "A2-LIS-001-EX01",
                "type": "single_choice",
                "title": "Practice: Tracking Corrections",
                "instructions": "Read the announcement excerpt: 'The train to Hue normally departs from Platform 2, but today it is departing from Platform 5.'",
                "questions": [
                    ("single_choice", "Which platform should passengers go to today?", {"options": [{"id": "2", "label": "Platform 2"}, {"id": "5", "label": "Platform 5"}]}, {"correct_option": "5"}, 1.0, "'but today it is departing from Platform 5' overrides the normal platform.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "A2-SPE-001-L01",
        "topic_code": "A2-SPE-001",
        "title": "Narrating Past Experiences & Giving Reasons",
        "summary": "Kể lại một chuyến đi hoặc trải nghiệm ngắn theo trình tự thời gian và giải thích lý do bằng because/so.",
        "language_policy": "bilingual",
        "estimated_minutes": 14,
        "blocks": [
            ("heading", {"text": "1. Building a 45-Second Connected Story"}),
            ("paragraph", {
                "text_en": "Instead of one-word answers, expand every A2 speaking turn with **Context (When/Where) → Action (What happened) → Reason/Feeling (Why)**.",
                "text_vi": "Áp dụng công thức 3 bước: Bối cảnh → Việc xảy ra → Cảm nhận/Lý do để nói tự nhiên và dài hơn mà không bị bí ý.",
            }),
            ("example", {"text": "Last weekend I went to a quiet bookstore in District 1 because I needed a grammar reference.", "translation_vi": "Cuối tuần trước mình đi một hiệu sách yên tĩnh ở Quận 1 vì cần tài liệu ngữ pháp.", "note": "Kết hợp Past Simple + 'because'."}),
            ("example", {"text": "First we had lunch by the river, and after that we rented bicycles.", "translation_vi": "Đầu tiên bọn mình ăn trưa ven sông, sau đó thuê xe đạp.", "note": "Dùng 'First... and after that...' để giữ mạch thời gian."}),
            ("example", {"text": "I prefer studying in the morning because my mind is fresher.", "translation_vi": "Mình thích học buổi sáng hơn vì đầu óc tỉnh táo hơn.", "note": "Nêu lựa chọn + lý do ngắn gọn."}),
            ("common_errors", {"items": [
                {"wrong": "Quên chia quá khứ khi kể chuyện cũ: 'Yesterday I go to the park and meet my friend.'", "correct": "Yesterday I went to the park and met my friend.", "explanation": "Giữ nhất quán Past Simple xuyên suốt câu chuyện quá khứ."},
            ]}),
            ("transfer_task", {"prompt": "Record a 45-second response in Speaking Studio describing your best day last week using at least two Past Simple verbs and 'because'."}),
        ],
        "exercises": [
            {
                "code": "A2-SPE-001-EX01",
                "type": "single_choice",
                "title": "Practice: Expanding Spoken Answers",
                "instructions": "Identify the strongest connected A2 answer.",
                "questions": [
                    ("single_choice", "Question: 'What did you do last Sunday?' Which response is best connected and accurate?", {"options": [{"id": "a", "label": "Cinema."}, {"id": "b", "label": "I went to the cinema with my cousin because we wanted to watch a new documentary."}, {"id": "c", "label": "Yesterday I go cinema."}]}, {"correct_option": "b"}, 1.0, "Response (b) uses accurate Past Simple and adds a clear reason.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "A2-REA-001-L01",
        "topic_code": "A2-REA-001",
        "title": "Reading Everyday Emails & Guessing Meaning from Context",
        "summary": "Đọc hiểu email sinh hoạt/công việc ngắn và đoán nghĩa từ mới dựa vào ngữ cảnh xung quanh.",
        "language_policy": "bilingual",
        "estimated_minutes": 15,
        "blocks": [
            ("heading", {"text": "1. Inferring Unfamiliar Words Without Stopping Every Line"}),
            ("paragraph", {
                "text_en": "You do not need a dictionary for every unfamiliar word. Look at the **part of speech**, **contrast words** (*but, however*), and **examples** in the same sentence to infer meaning.",
                "text_vi": "Đừng dừng tra từ điển ngay lập tức. Quan sát từ loại và vế đối lập/giải thích ngay bên cạnh sẽ giúp bạn đoán được 70% nghĩa từ mới.",
            }),
            ("example", {"text": "The hotel was **spotless** — every floor and window looked brand new.", "translation_vi": "Khách sạn sạch không tì vết — mọi sàn nhà và cửa sổ trông như mới.", "note": "Vế sau dấu gạch ngang giải thích trực tiếp nghĩa của 'spotless'."}),
            ("example", {"text": "Although the café was **crowded**, we still found a small table in the corner.", "translation_vi": "Dù quán cà phê rất đông đúc, chúng tôi vẫn tìm được một bàn nhỏ ở góc.", "note": "'Although... still found a small table' gợi ý 'crowded' = rất đông."}),
            ("example", {"text": "Subject: Rescheduling Friday's Call — Hi Linh, could we move our call to 2 p.m.?", "translation_vi": "Tiêu đề email cho biết ngay mục đích chính của bức thư.", "note": "Luôn đọc dòng Subject đầu tiên."}),
            ("common_errors", {"items": [
                {"wrong": "Dừng lại tra mọi từ lạ rồi quên luôn ý chính cả đoạn", "correct": "Đọc hết đoạn để nắm ý chính trước, chỉ tra các từ khóa lặp lại hoặc cản trở hiểu nghĩa", "explanation": "Giúp duy trì tốc độ đọc và tư duy bằng tiếng Anh."},
            ]}),
            ("transfer_task", {"prompt": "Open the A2 Reading task in Reading Workspace and infer two unfamiliar words before checking the vocabulary annotations."}),
        ],
        "exercises": [
            {
                "code": "A2-REA-001-EX01",
                "type": "reading_comprehension",
                "title": "Practice: Context Clues",
                "instructions": "Use context clues to infer meaning.",
                "questions": [
                    ("reading_comprehension", "In 'The instructions were **concise** — only three short bullet points instead of a long manual', what does 'concise' mean?", {"options": [{"id": "a", "label": "Very confusing"}, {"id": "b", "label": "Short and clear"}, {"id": "c", "label": "Written in another language"}]}, {"correct_option": "b"}, 1.0, "'only three short bullet points instead of a long manual' directly explains 'concise'.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "A2-WRI-001-L01",
        "topic_code": "A2-WRI-001",
        "title": "Writing Informal Emails & Coherent Short Paragraphs",
        "summary": "Viết email thân mật (mở đầu, nội dung 1 đoạn mạch lạc, kết thư) và tự soát lỗi thì/mạo từ.",
        "language_policy": "bilingual",
        "estimated_minutes": 16,
        "blocks": [
            ("heading", {"text": "1. Structure of a Clear Informal Email"}),
            ("paragraph", {
                "text_en": "An effective A2 informal email has four parts: **Friendly greeting** (*Hi Minh,*), **Opening line** (*Hope you're doing well!*), **Main message** (event/plan with linkers *first, then, because*), and **Warm closing** (*See you soon, / Best,*).",
                "text_vi": "Sau khi viết xong, luôn dành 2 phút tự rà 3 lỗi kinh điển: (1) động từ đã chia đúng thì chưa, (2) có quên mạo từ a/an/the không, (3) đã tách câu rõ ràng chưa.",
            }),
            ("example", {"text": "Hi Khoa, Hope you're having a great week!", "translation_vi": "Chào Khoa, hy vọng tuần này của bạn thật tốt!", "note": "Mở đầu thân mật, tự nhiên."}),
            ("example", {"text": "Next Saturday I'm organizing a small picnic at West Lake. Would you like to join us?", "translation_vi": "Thứ Bảy tới mình tổ chức picnic nhỏ ở Hồ Tây. Bạn có muốn tham gia không?", "note": "Nêu kế hoạch + lời mời rõ ràng."}),
            ("example", {"text": "Let me know if you can make it. Best, An", "translation_vi": "Nhắn mình biết nếu bạn đi được nhé. Thân, An", "note": "'make it' = có thể sắp xếp đến tham gia."}),
            ("common_errors", {"items": [
                {"wrong": "Viết cả đoạn dài 60 từ không có dấu chấm câu (run-on sentence)", "correct": "Chia thành các câu ngắn 10–18 từ rõ ràng, dùng từ nối hợp lý", "explanation": "Câu ngắn, rõ ý giúp người đọc hiểu ngay và ít sai ngữ pháp."},
            ]}),
            ("transfer_task", {"prompt": "Write a 70–100 word informal email in Writing Workspace inviting a friend to a weekend coffee meetup and suggesting time and place."}),
        ],
        "exercises": [
            {
                "code": "A2-WRI-001-EX01",
                "type": "single_choice",
                "title": "Practice: Email Register & Structure",
                "instructions": "Select the most appropriate line for an informal email to a friend.",
                "questions": [
                    ("single_choice", "Which closing best fits an informal email to a close friend?", {"options": [{"id": "a", "label": "Yours faithfully,"}, {"id": "b", "label": "See you soon,"}, {"id": "c", "label": "To whom it may concern,"}]}, {"correct_option": "b"}, 1.0, "'See you soon,' fits friendly/informal emails; 'Yours faithfully,' is highly formal.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "A2-COM-001-L01",
        "topic_code": "A2-COM-001",
        "title": "Invitations, Polite Refusals & Everyday Advice",
        "summary": "Cách mời, nhận lời, từ chối khéo kèm lý do và đưa ra lời khuyên thân thiện.",
        "language_policy": "bilingual",
        "estimated_minutes": 14,
        "blocks": [
            ("heading", {"text": "1. Declining Politely Without Sounding Rude"}),
            ("paragraph", {
                "text_en": "In English pragmatics, a flat 'No, I can't' sounds abrupt. A polite refusal normally has three soft elements: **Appreciation** (*I'd love to,*), **Reason** (*but I have to finish a report*), and **Optional alternative** (*How about next week?*).",
                "text_vi": "Từ chối lịch sự gồm 3 nhịp: **Cảm ơn/Thể hiện thiện chí → Nêu ngắn gọn lý do → Gợi ý dịp khác**.",
            }),
            ("example", {"text": "I'd love to join you, but I'm visiting my parents this Sunday. How about next Saturday?", "translation_vi": "Mình rất muốn đi, nhưng Chủ nhật này mình về thăm bố mẹ. Thứ Bảy tuần sau thì sao?", "note": "Cấu trúc từ chối khéo chuẩn mực."}),
            ("example", {"text": "Why don't you try listening to a 10-minute podcast on your commute?", "translation_vi": "Sao bạn không thử nghe podcast 10 phút lúc đi làm nhỉ?", "note": "'Why don't you + V' = gợi ý/lời khuyên nhẹ nhàng."}),
            ("example", {"text": "I see your point, though I think the earlier train is safer.", "translation_vi": "Mình hiểu ý bạn, nhưng mình nghĩ chuyến tàu sớm hơn an toàn hơn.", "note": "Ghi nhận ý người kia trước khi bày tỏ ý kiến khác."}),
            ("common_errors", {"items": [
                {"wrong": "No. I am busy.", "correct": "Thanks for inviting me, I'd love to, but I'm tied up this evening.", "explanation": "Thêm lời cảm ơn và lý do mềm giúp giữ thiện cảm."},
            ]}),
            ("transfer_task", {"prompt": "Write a polite refusal to a dinner invitation from a coworker and propose lunch tomorrow instead."}),
        ],
        "exercises": [
            {
                "code": "A2-COM-001-EX01",
                "type": "single_choice",
                "title": "Practice: Polite Refusal Strategy",
                "instructions": "Choose the most pragmatically polite refusal.",
                "questions": [
                    ("single_choice", "A colleague invites you for lunch, but you have a deadline. Best reply:", {"options": [{"id": "a", "label": "No, I have work."}, {"id": "b", "label": "Thanks for asking! I'd love to, but I need to finish a report by 1 p.m. Maybe tomorrow?"}, {"id": "c", "label": "You shouldn't invite me today."}]}, {"correct_option": "b"}, 1.0, "Appreciation + brief reason + alternative keeps workplace rapport warm.", "U"),
                ],
            }
        ],
    },
]
