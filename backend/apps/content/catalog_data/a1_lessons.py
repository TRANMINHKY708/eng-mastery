"""Original A1 lessons (10 topics across all 8 domains). Language policy: vi_first."""

A1_LESSONS = [
    {
        "lesson_code": "A1-GRA-001-L01",
        "topic_code": "A1-GRA-001",
        "title": "Using 'be' (am / is / are) in Statements, Negatives & Questions",
        "summary": "Nắm chắc động từ 'be' ở cả 3 thể khẳng định, phủ định và câu hỏi, tránh lỗi bỏ 'be' trước tính từ.",
        "language_policy": "vi_first",
        "estimated_minutes": 15,
        "blocks": [
            ("heading", {"text": "1. Ba thể của động từ 'be' ở hiện tại"}),
            ("paragraph", {
                "text_vi": "Trong tiếng Anh, trước **tính từ** (*tired, ready*), **danh từ nghề nghiệp** (*a teacher*), hoặc **vị trí** (*at home*) luôn bắt buộc có **am / is / are**. Câu phủ định thêm **not**, câu hỏi đảo **am/is/are** lên trước chủ ngữ.",
                "text_en": "Use am/is/are before adjectives, nouns, and locations; invert subject and 'be' in questions.",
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
            ("example", {"text": "She isn't at home right now.", "translation_vi": "Hiện tại cô ấy không ở nhà.", "note": "Phủ định rút gọn: isn't = is not."}),
            ("example", {"text": "Are you from Da Nang?", "translation_vi": "Bạn đến từ Đà Nẵng phải không?", "note": "Đảo 'Are' lên trước 'you' trong câu hỏi."}),
            ("common_errors", {"items": [
                {"wrong": "I very tired today.", "correct": "I am very tired today.", "explanation": "Không bỏ 'am' trước tính từ."},
                {"wrong": "You are a student?", "correct": "Are you a student?", "explanation": "Câu hỏi chuẩn cần đảo 'Are' lên đầu."},
            ]}),
            ("transfer_task", {"prompt": "Viết 2 câu khẳng định, 1 câu phủ định và 2 câu hỏi với am/is/are về bản thân và gia đình bạn."}),
        ],
        "exercises": [
            {
                "code": "A1-GRA-001-EX01",
                "type": "fill_blank",
                "title": "Practice: am / is / are in Context",
                "instructions": "Hoàn thành câu khẳng định, phủ định và câu hỏi với 'be'.",
                "questions": [
                    ("single_choice", "My parents ___ from Hue.", {"options": [{"id": "am", "label": "am"}, {"id": "is", "label": "is"}, {"id": "are", "label": "are"}]}, {"correct_option": "are"}, 1.0, "'My parents' là số nhiều nên dùng 'are'.", "R"),
                    ("fill_blank", "She ___ (not) busy right now.", {"placeholder": "is not / isn't"}, {"accepted_answers": ["is not", "isn't"]}, 1.0, "Phủ định với 'she' là 'is not' hoặc 'isn't'.", "U"),
                    ("true_false", "Is this sentence grammatically correct? 'I very happy today.'", {}, {"correct": False}, 1.0, "Sai — cần có 'am' trước tính từ 'happy'.", "U"),
                    ("matching", "Match each subject with the correct form of 'be'.", {"left": ["I", "He", "They"], "right": ["am", "is", "are"]}, {"pairs": {"I": "am", "He": "is", "They": "are"}}, 2.0, "I am, He is, They are.", "A"),
                ],
            }
        ],
    },
    {
        "lesson_code": "A1-GRA-002-L01",
        "topic_code": "A1-GRA-002",
        "title": "Present Simple vs. Present Continuous Foundations",
        "summary": "Phân biệt Hiện tại đơn (thói quen, sự thật) và Hiện tại tiếp diễn (hành động đang diễn ra ngay lúc nói).",
        "language_policy": "vi_first",
        "estimated_minutes": 18,
        "blocks": [
            ("heading", {"text": "1. Thói quen hằng ngày vs. Đang diễn ra ngay lúc này"}),
            ("paragraph", {
                "text_vi": "**Present Simple** dùng cho thói quen, lịch trình và sự thật hiển nhiên (lưu ý thêm **-s/-es** với *he/she/it* và dùng trợ động từ **do/does** ở phủ định, câu hỏi). **Present Continuous** (`am/is/are + V-ing`) dùng cho hành động **đang diễn ra ngay lúc nói** (*now, at the moment*).",
                "text_en": "Use Present Simple for routines/facts and Present Continuous (be + V-ing) for actions in progress now.",
            }),
            ("table", {
                "headers": ["Thì", "Công thức", "Dấu hiệu thường gặp", "Ví dụ"],
                "rows": [
                    ["Present Simple", "S + V(s/es) / don't, doesn't + V", "every day, usually, always", "He drinks coffee every morning."],
                    ["Present Continuous", "S + am/is/are + V-ing", "now, right now, at the moment", "He is drinking tea right now."],
                ],
            }),
            ("example", {"text": "She works in a bank, but today she is working from home.", "translation_vi": "Cô ấy làm ở ngân hàng, nhưng hôm nay cô ấy đang làm việc tại nhà.", "note": "Thói quen lâu dài (works) vs. tình huống tạm thời hôm nay (is working)."}),
            ("example", {"text": "Does your brother play football? — No, he doesn't.", "translation_vi": "Anh trai bạn có chơi bóng đá không? — Không.", "note": "Đã có 'Does' thì động từ chính 'play' giữ nguyên mẫu."}),
            ("example", {"text": "Listen! Someone is knocking at the door.", "translation_vi": "Nghe kìa! Ai đó đang gõ cửa.", "note": "Tín hiệu 'Listen!' báo hiệu hành động đang xảy ra."}),
            ("common_errors", {"items": [
                {"wrong": "He don't like coffee.", "correct": "He doesn't like coffee.", "explanation": "Với he/she/it phải dùng 'doesn't'."},
                {"wrong": "Does she speaks English?", "correct": "Does she speak English?", "explanation": "Sau 'Does', động từ trở về nguyên mẫu không '-s'."},
                {"wrong": "I reading a book now.", "correct": "I am reading a book now.", "explanation": "Present Continuous bắt buộc có 'am/is/are' trước V-ing."},
            ]}),
            ("transfer_task", {"prompt": "Viết 2 câu Present Simple về thói quen buổi sáng của bạn và 2 câu Present Continuous mô tả việc bạn hoặc người xung quanh đang làm lúc này."}),
        ],
        "exercises": [
            {
                "code": "A1-GRA-002-EX01",
                "type": "fill_blank",
                "title": "Practice: Present Simple vs Continuous",
                "instructions": "Chọn hoặc chia đúng dạng động từ.",
                "questions": [
                    ("single_choice", "My sister ___ to work by bus every day.", {"options": [{"id": "a", "label": "go"}, {"id": "b", "label": "goes"}, {"id": "c", "label": "is going"}]}, {"correct_option": "b"}, 1.0, "'every day' là thói quen và 'My sister' là ngôi 3 số ít -> 'goes'.", "U"),
                    ("fill_blank", "Look! It ___ (rain) outside right now.", {"placeholder": "am/is/are + V-ing"}, {"accepted_answers": ["is raining", "'s raining"]}, 1.0, "'Look!' và 'right now' -> Present Continuous 'is raining'.", "U"),
                    ("error_correction", "Sửa lỗi trong: 'Does he likes tea?' -> Viết lại câu đúng:", {"placeholder": "Does he like tea?"}, {"accepted_answers": ["Does he like tea?", "Does he like tea"]}, 2.0, "Sau 'Does', động từ chính 'like' giữ nguyên mẫu.", "A"),
                ],
            }
        ],
    },
    {
        "lesson_code": "A1-GRA-003-L01",
        "topic_code": "A1-GRA-003",
        "title": "Articles (a/an/the), There is/are & Basic Prepositions",
        "summary": "Chọn đúng a/an/the, mô tả sự tồn tại với there is/there are và vị trí bằng in/on/under/next to.",
        "language_policy": "vi_first",
        "estimated_minutes": 16,
        "blocks": [
            ("heading", {"text": "1. Mạo từ a / an / the và cấu trúc There is / There are"}),
            ("paragraph", {
                "text_vi": "Dùng **a** trước âm phụ âm (*a book, a university*), **an** trước âm nguyên âm (*an apple, an hour*), và **the** khi cả người nói lẫn người nghe đều biết rõ vật nào đang được nhắc tới. Để nói 'có cái gì ở đâu', dùng **There is** (số ít) và **There are** (số nhiều) — **không dùng 'Have'** đứng đầu câu.",
                "text_en": "Choose a/an by initial sound, use 'the' for specific/known items, and use there is/are for existence.",
            }),
            ("example", {"text": "There is an apple on the table.", "translation_vi": "Có một quả táo trên bàn.", "note": "'apple' bắt đầu bằng âm nguyên âm -> 'an'; 'on' = trên bề mặt."}),
            ("example", {"text": "There are two chairs next to the window.", "translation_vi": "Có hai chiếc ghế cạnh cửa sổ.", "note": "Số nhiều -> 'There are'; 'next to' = ngay bên cạnh."}),
            ("example", {"text": "I have a cat. The cat is under the bed.", "translation_vi": "Tôi có một con mèo. Con mèo đó đang ở dưới gầm giường.", "note": "Lần đầu nhắc dùng 'a', lần sau đã xác định dùng 'the'."}),
            ("common_errors", {"items": [
                {"wrong": "Have three books on the desk.", "correct": "There are three books on the desk.", "explanation": "Không dịch từng chữ 'Có...' thành 'Have...' đứng đầu câu."},
                {"wrong": "an university", "correct": "a university", "explanation": "'university' phát âm bắt đầu bằng phụ âm /j/ (/juː.../), nên dùng 'a'."},
            ]}),
            ("transfer_task", {"prompt": "Mô tả bàn làm việc hoặc phòng ngủ của bạn bằng 4 câu dùng 'There is / There are' kết hợp 'in, on, under, next to'."}),
        ],
        "exercises": [
            {
                "code": "A1-GRA-003-EX01",
                "type": "single_choice",
                "title": "Practice: Articles & There is/are",
                "instructions": "Chọn mạo từ và cấu trúc chính xác.",
                "questions": [
                    ("single_choice", "___ a quiet café next to my office.", {"options": [{"id": "a", "label": "Have"}, {"id": "b", "label": "There is"}, {"id": "c", "label": "There are"}]}, {"correct_option": "b"}, 1.0, "Dùng 'There is' cho 1 danh từ số ít ('a quiet café').", "U"),
                    ("single_choice", "She waited for ___ hour.", {"options": [{"id": "a", "label": "a"}, {"id": "b", "label": "an"}, {"id": "c", "label": "the"}]}, {"correct_option": "b"}, 1.0, "'hour' có âm h câm (/aʊər/), bắt đầu bằng âm nguyên âm -> 'an hour'.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "A1-VOC-001-L01",
        "topic_code": "A1-VOC-001",
        "title": "Family, Home & Everyday Routine Collocations",
        "summary": "Học từ vựng gia đình, nhà cửa và các cụm động từ – danh từ tự nhiên cho sinh hoạt hằng ngày.",
        "language_policy": "vi_first",
        "estimated_minutes": 15,
        "blocks": [
            ("heading", {"text": "1. Học theo cụm tự nhiên (Collocations) thay vì từ rời"}),
            ("paragraph", {
                "text_vi": "Người bản ngữ nói **have breakfast** (ăn sáng), **take a shower** (tắm vòi sen), **do homework** (làm bài tập), **go to bed** (đi ngủ). Học cả cụm giúp bạn nói tự nhiên và tránh lỗi dịch từng từ từ tiếng Việt.",
                "text_en": "Learning routine verbs paired with their natural nouns prevents literal translation errors.",
            }),
            ("table", {
                "headers": ["Cụm tiếng Anh", "Nghĩa tiếng Việt", "Ví dụ"],
                "rows": [
                    ["wake up / get up", "thức giấc / ra khỏi giường", "I wake up at 6:30."],
                    ["have breakfast / lunch / dinner", "ăn sáng / trưa / tối", "We have dinner at 7 p.m."],
                    ["go to work / go home", "đi làm / về nhà (không 'to' trước home)", "She goes home at 5:30."],
                    ["do the dishes / cook dinner", "rửa bát / nấu bữa tối", "I cook dinner in the kitchen."],
                ],
            }),
            ("example", {"text": "I have breakfast with my parents in the kitchen.", "translation_vi": "Tôi ăn sáng cùng bố mẹ trong bếp.", "note": "Không dùng mạo từ 'a' trước 'breakfast' khi nói chung."}),
            ("example", {"text": "My older sister goes home at 6 p.m.", "translation_vi": "Chị gái tôi về nhà lúc 6 giờ chiều.", "note": "Nói 'go home', không nói 'go to home'."}),
            ("example", {"text": "After dinner, I review English for twenty minutes.", "translation_vi": "Sau bữa tối, tôi ôn tiếng Anh 20 phút.", "note": "Kết hợp cụm thời gian với thói quen học."}),
            ("common_errors", {"items": [
                {"wrong": "I go to home at 6 p.m.", "correct": "I go home at 6 p.m.", "explanation": "'home' làm trạng từ chỉ hướng không cần giới từ 'to'."},
                {"wrong": "I eat a breakfast.", "correct": "I have breakfast.", "explanation": "Không thêm 'a' trước tên bữa ăn thông thường."},
            ]}),
            ("transfer_task", {"prompt": "Viết lịch sinh hoạt 5 mốc giờ trong ngày của bạn dùng ít nhất 4 cụm từ trong bảng trên."}),
        ],
        "exercises": [
            {
                "code": "A1-VOC-001-EX01",
                "type": "single_choice",
                "title": "Practice: Daily Routine Collocations",
                "instructions": "Chọn cụm từ tự nhiên nhất.",
                "questions": [
                    ("single_choice", "I usually ___ at 7:00 a.m.", {"options": [{"id": "a", "label": "have breakfast"}, {"id": "b", "label": "eat a breakfast"}, {"id": "c", "label": "make a breakfast meal"}]}, {"correct_option": "a"}, 1.0, "'have breakfast' là cụm tự nhiên và không có 'a'.", "R"),
                    ("error_correction", "Sửa lỗi trong: 'She goes to home early.' -> Viết câu đúng:", {"placeholder": "She goes home early."}, {"accepted_answers": ["She goes home early.", "She goes home early"]}, 2.0, "Dùng 'goes home' (không có 'to').", "A"),
                ],
            }
        ],
    },
    {
        "lesson_code": "A1-PRO-001-L01",
        "topic_code": "A1-PRO-001",
        "title": "Short /ɪ/ vs. Long /iː/ & Pronouncing -s / -es Endings",
        "summary": "Khắc phục hai lỗi phát âm phổ biến nhất của người Việt: cặp nguyên âm ngắn/dài và nuốt âm cuối -s.",
        "language_policy": "vi_first",
        "estimated_minutes": 14,
        "blocks": [
            ("heading", {"text": "1. Cặp âm /ɪ/ – /iː/ và 3 cách đọc đuôi -s/-es"}),
            ("paragraph", {
                "text_vi": "Trong tiếng Anh, độ rõ phụ âm cuối và chất lượng nguyên âm quyết định người nghe có hiểu đúng từ hay không (*ship* khác *sheep*, *live* khác *leave*). Với đuôi **-s/-es**, có 3 cách đọc phụ thuộc âm cuối ngay trước nó: **/s/** (sau âm vô thanh /p,t,k,f/), **/z/** (sau âm hữu thanh & nguyên âm), và **/ɪz/** (sau âm xuýt /s,z,ʃ,tʃ,dʒ/).",
                "text_en": "Distinguish /ɪ/ vs /iː/ and pronounce final -s/-es clearly as /s/, /z/, or /ɪz/.",
            }),
            ("example", {"text": "ship /ʃɪp/ (con tàu) vs. sheep /ʃiːp/ (con cừu)", "translation_vi": "/ɪ/ thả lỏng môi ngắn; /iː/ căng nhẹ khóe miệng và kéo dài hơn.", "note": "Thử đặt câu: 'The sheep is on the ship.'"}),
            ("example", {"text": "books /bʊks/ (/s/) — bags /bæɡz/ (/z/) — watches /ˈwɒtʃɪz/ (/ɪz/)", "translation_vi": "Ba quy tắc đọc đuôi -s/-es chuẩn.", "note": "Đừng bỏ qua âm gió cuối từ."}),
            ("example", {"text": "sit /sɪt/ vs. seat /siːt/", "translation_vi": "Ngồi (động từ) vs. Ghế ngồi (danh từ).", "note": "Luyện tập: 'Please sit in this seat.'"}),
            ("common_errors", {"items": [
                {"wrong": "Bỏ hoàn toàn đuôi -s: 'three book', 'he work'", "correct": "three books /bʊks/, he works /wɜːrks/", "explanation": "Mất âm cuối dễ gây nhầm số ít/số nhiều và sai ngữ pháp khi nói."},
            ]}),
            ("transfer_task", {"prompt": "Mở Pronunciation Lab (PRO-A1-001) để nghe và đọc theo 3 cặp từ tối thiểu /ɪ/ – /iː/."}),
        ],
        "exercises": [
            {
                "code": "A1-PRO-001-EX01",
                "type": "categorization",
                "title": "Practice: -s / -es Pronunciation Rules",
                "instructions": "Xác định cách phát âm đuôi -s/-es.",
                "questions": [
                    ("single_choice", "Đuôi -es trong từ 'watches' được phát âm là:", {"options": [{"id": "s", "label": "/s/"}, {"id": "z", "label": "/z/"}, {"id": "iz", "label": "/ɪz/"}]}, {"correct_option": "iz"}, 1.0, "Kết thúc bằng âm /tʃ/ -> thêm 1 âm tiết /ɪz/.", "U"),
                    ("single_choice", "Từ nào chứa âm nguyên âm dài /iː/?", {"options": [{"id": "a", "label": "sit"}, {"id": "b", "label": "seat"}, {"id": "c", "label": "ship"}]}, {"correct_option": "b"}, 1.0, "'seat' phát âm là /siːt/.", "R"),
                ],
            }
        ],
    },
    {
        "lesson_code": "A1-LIS-001-L01",
        "topic_code": "A1-LIS-001",
        "title": "Listening for Details: Times, Prices & Short Dialogues",
        "summary": "Chiến lược nghe bắt thông tin cụ thể (giờ giấc, số phòng, giá tiền) trong hội thoại ngắn tốc độ chậm–rõ.",
        "language_policy": "vi_first",
        "estimated_minutes": 14,
        "blocks": [
            ("heading", {"text": "1. Quy trình nghe 2 bước: Gist (Ý chính) → Detail (Chi tiết)"}),
            ("paragraph", {
                "text_vi": "Đừng mở transcript ngay lần nghe đầu tiên. Lần 1 nghe để hiểu **ai đang nói, ở đâu, về việc gì**. Lần 2 nghe để bắt **con số cụ thể** (giờ, phòng, giá tiền). Sau khi trả lời mới mở transcript đối chiếu chỗ mình nghe sót.",
                "text_en": "Listen once for general context, listen again for specific numbers/places, then check the transcript after answering.",
            }),
            ("example", {"text": "A: What time does the class start? — B: At nine fifteen, in Room 204.", "translation_vi": "Lớp bắt đầu mấy giờ? — 9 giờ 15, ở phòng 204.", "note": "Chú ý hai cách đọc giờ: 9:15 = 'nine fifteen' hoặc 'a quarter past nine'."}),
            ("example", {"text": "A: How much is this sandwich? — B: It's four dollars fifty.", "translation_vi": "Chiếc bánh này bao nhiêu tiền? — 4 đô la 50 xu.", "note": "Bắt đơn vị tiền tệ và số thập phân."}),
            ("example", {"text": "Coffee is available near the main entrance at 10:30.", "translation_vi": "Cà phê có sẵn gần cổng chính lúc 10:30.", "note": "Ghi nhanh từ khóa: Coffee / entrance / 10:30."}),
            ("common_errors", {"items": [
                {"wrong": "Vừa nghe vừa đọc transcript ngay từ lần đầu", "correct": "Nghe không transcript trước, nộp bài xong mới kiểm tra transcript", "explanation": "Đọc trước khiến não luyện mắt đọc thay vì luyện tai nghe."},
            ]}),
            ("transfer_task", {"prompt": "Chuyển sang Listening Studio và hoàn thành bài LIS-A1-001 (Arriving at a Language Workshop)."}),
        ],
        "exercises": [
            {
                "code": "A1-LIS-001-EX01",
                "type": "single_choice",
                "title": "Practice: Time & Price Expressions",
                "instructions": "Kiểm tra nhận diện cách đọc giờ và giá tiền.",
                "questions": [
                    ("single_choice", "'A quarter past nine' tương ứng với mấy giờ?", {"options": [{"id": "a", "label": "9:15"}, {"id": "b", "label": "9:30"}, {"id": "c", "label": "8:45"}]}, {"correct_option": "a"}, 1.0, "'a quarter' = 15 phút; 'past nine' = hơn 9 giờ -> 9:15.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "A1-SPE-001-L01",
        "topic_code": "A1-SPE-001",
        "title": "Self-Introduction, Personal Q&A & Asking for Help",
        "summary": "Tự giới thiệu 4–5 câu mạch lạc và đặt câu hỏi làm quen cơ bản (Where do you live? What do you do?).",
        "language_policy": "vi_first",
        "estimated_minutes": 14,
        "blocks": [
            ("heading", {"text": "1. Cấu trúc bài tự giới thiệu 30 giây"}),
            ("paragraph", {
                "text_vi": "Một phần tự giới thiệu A1 rõ ràng gồm 4 ý nối tiếp: (1) **Tên**, (2) **Nơi sống**, (3) **Công việc/Học tập**, (4) **Sở thích hoặc mục tiêu học tiếng Anh**.",
                "text_en": "Structure a clear A1 introduction with name, city, job/study, and one hobby.",
            }),
            ("example", {"text": "Hi, I'm Linh. I live in Hanoi and I work as a software tester.", "translation_vi": "Chào bạn, mình là Linh. Mình sống ở Hà Nội và làm kiểm thử phần mềm.", "note": "Dùng 'work as a + nghề nghiệp'."}),
            ("example", {"text": "In my free time, I like reading and cooking.", "translation_vi": "Lúc rảnh, mình thích đọc sách và nấu ăn.", "note": "'like + V-ing' diễn tả sở thích."}),
            ("example", {"text": "Sorry, could you speak a little more slowly, please?", "translation_vi": "Xin lỗi, bạn có thể nói chậm hơn một chút được không?", "note": "Chiến lược tương tác quan trọng để duy trì hội thoại."}),
            ("common_errors", {"items": [
                {"wrong": "I like play football.", "correct": "I like playing football. / I like to play football.", "explanation": "Sau 'like' dùng V-ing hoặc to-V, không dùng động từ trần."},
            ]}),
            ("transfer_task", {"prompt": "Ghi âm 30 giây tự giới thiệu bản thân trong Speaking Studio và nghe lại để tự chấm độ rõ lời."}),
        ],
        "exercises": [
            {
                "code": "A1-SPE-001-EX01",
                "type": "single_choice",
                "title": "Practice: Personal Q&A",
                "instructions": "Chọn câu hỏi và câu trả lời phù hợp.",
                "questions": [
                    ("single_choice", "Để hỏi nghề nghiệp một cách tự nhiên, người bản ngữ thường hỏi:", {"options": [{"id": "a", "label": "What do you do?"}, {"id": "b", "label": "How do you do?"}, {"id": "c", "label": "Where do you do?"}]}, {"correct_option": "a"}, 1.0, "'What do you do?' là câu hỏi nghề nghiệp chuẩn mực.", "R"),
                ],
            }
        ],
    },
    {
        "lesson_code": "A1-REA-001-L01",
        "topic_code": "A1-REA-001",
        "title": "Reading Short Notices, Messages & Personal Forms",
        "summary": "Tìm thông tin tường minh (ngày, giờ, địa điểm, người liên hệ) trong thông báo ngắn và tin nhắn hằng ngày.",
        "language_policy": "vi_first",
        "estimated_minutes": 14,
        "blocks": [
            ("heading", {"text": "1. Kỹ thuật quét thông tin (Scanning) trên thông báo ngắn"}),
            ("paragraph", {
                "text_vi": "Khi đọc thông báo hoặc tin nhắn ngắn, hãy đọc **câu hỏi trước** để biết cần tìm loại thông tin nào (When = thời gian, Where = địa điểm, Who = ai, How much = giá tiền), sau đó quét mắt tìm đúng từ khóa trong văn bản.",
                "text_en": "Read the question first to identify target Wh- details, then scan the notice for explicit facts.",
            }),
            ("example", {"text": "NOTICE: Library closes at 5:00 p.m. on Sunday. Return all books to Desk B.", "translation_vi": "THÔNG BÁO: Thư viện đóng cửa lúc 5 giờ chiều Chủ nhật. Trả sách tại Quầy B.", "note": "Tìm nhanh: When? Sunday 5:00 p.m. / Where? Desk B."}),
            ("example", {"text": "Hi Mai, I'm running 10 minutes late. Let's meet inside the café at 3:10. — Tuan", "translation_vi": "Mai ơi, mình trễ 10 phút. Gặp nhau bên trong quán cà phê lúc 3:10 nhé.", "note": "Chú ý thông tin cập nhật mới nhất (3:10, inside the café)."}),
            ("example", {"text": "Registration Form — First Name: Minh | Last Name: Nguyen | Phone: 0912-345-678", "translation_vi": "Biểu mẫu đăng ký: phân biệt First Name (tên) và Last Name/Surname (họ).", "note": "Lỗi điền nhầm First/Last name rất phổ biến."}),
            ("common_errors", {"items": [
                {"wrong": "Điền Họ (Nguyen) vào ô First Name", "correct": "First Name = Tên (Minh), Last Name / Family Name = Họ (Nguyen)", "explanation": "Trong biểu mẫu tiếng Anh, Family/Last Name là Họ."},
            ]}),
            ("transfer_task", {"prompt": "Đọc một email hoặc thông báo ngắn bằng tiếng Anh và gạch chân 3 yếu tố: Who, When, Where."}),
        ],
        "exercises": [
            {
                "code": "A1-REA-001-EX01",
                "type": "reading_comprehension",
                "title": "Practice: Short Notice Comprehension",
                "instructions": "Đọc thông báo: 'English Club meets every Wednesday at 6:30 p.m. in Room 102. Free for all members.' và trả lời.",
                "questions": [
                    ("reading_comprehension", "Câu lạc bộ tiếng Anh họp vào thứ mấy?", {"options": [{"id": "a", "label": "Tuesday"}, {"id": "b", "label": "Wednesday"}, {"id": "c", "label": "Friday"}]}, {"correct_option": "b"}, 1.0, "Thông báo ghi rõ 'every Wednesday'.", "R"),
                    ("reading_comprehension", "Thành viên tham gia có phải đóng phí không?", {"options": [{"id": "a", "label": "Có"}, {"id": "b", "label": "Không (Free)"}]}, {"correct_option": "b"}, 1.0, "'Free for all members' nghĩa là miễn phí cho tất cả thành viên.", "R"),
                ],
            }
        ],
    },
    {
        "lesson_code": "A1-WRI-001-L01",
        "topic_code": "A1-WRI-001",
        "title": "Writing Simple Sentences, Short Notes & Using and/but/because",
        "summary": "Viết đoạn ngắn 4–6 câu đúng cấu trúc, nối ý đơn giản bằng and, but, because và kiểm tra dấu câu.",
        "language_policy": "vi_first",
        "estimated_minutes": 15,
        "blocks": [
            ("heading", {"text": "1. Ghép hai câu đơn gọn gàng bằng and / but / because"}),
            ("paragraph", {
                "text_vi": "Để bài viết A1 không bị rời rạc, hãy dùng 3 từ nối cốt lõi: **and** (bổ sung), **but** (tương phản), và **because** (nêu lý do). Kiểm tra mỗi mệnh đề đều có đủ Chủ ngữ + Động từ.",
                "text_en": "Connect simple sentences naturally using and (addition), but (contrast), and because (reason).",
            }),
            ("example", {"text": "I live in Da Nang and I work near the beach.", "translation_vi": "Tôi sống ở Đà Nẵng và làm việc gần biển.", "note": "'and' nối hai thông tin bổ sung."}),
            ("example", {"text": "English pronunciation is difficult, but I practice every day.", "translation_vi": "Phát âm tiếng Anh khó, nhưng tôi luyện tập mỗi ngày.", "note": "'but' nối hai vế đối lập."}),
            ("example", {"text": "I study English because I want a better job.", "translation_vi": "Tôi học tiếng Anh vì tôi muốn một công việc tốt hơn.", "note": "'because' đứng trước mệnh đề lý do; không dùng thêm 'so' trong cùng câu."}),
            ("common_errors", {"items": [
                {"wrong": "Because I am tired, so I go to bed early.", "correct": "Because I am tired, I go to bed early. / I am tired, so I go to bed early.", "explanation": "Tiếng Anh KHÔNG dùng đồng thời cả 'because' và 'so' trong một câu."},
            ]}),
            ("transfer_task", {"prompt": "Viết một ghi chú ngắn 5 câu giới thiệu bản thân, trong đó sử dụng ít nhất 1 câu với 'and', 1 câu với 'but', và 1 câu với 'because'."}),
        ],
        "exercises": [
            {
                "code": "A1-WRI-001-EX01",
                "type": "single_choice",
                "title": "Practice: Joining Simple Sentences",
                "instructions": "Chọn từ nối chính xác và phát hiện lỗi thừa 'because... so'.",
                "questions": [
                    ("single_choice", "I like coffee, ___ I don't drink it at night.", {"options": [{"id": "a", "label": "and"}, {"id": "b", "label": "but"}, {"id": "c", "label": "because"}]}, {"correct_option": "b"}, 1.0, "Hai vế tương phản -> dùng 'but'.", "U"),
                    ("true_false", "Câu sau đúng ngữ pháp tiếng Anh chuẩn: 'Because it is late, so we go home.'", {}, {"correct": False}, 1.0, "Sai — chỉ dùng 'Because' HOẶC 'so', không dùng cả hai.", "U"),
                ],
            }
        ],
    },
    {
        "lesson_code": "A1-COM-001-L01",
        "topic_code": "A1-COM-001",
        "title": "Polite Requests, Offers, Apologies & Turn-Taking",
        "summary": "Đặt lời đề nghị lịch sự (Can I / Could you), đưa ra lời giúp đỡ (Would you like...?) và xin lỗi đúng mức độ.",
        "language_policy": "vi_first",
        "estimated_minutes": 12,
        "blocks": [
            ("heading", {"text": "1. Bốn hành vi giao tiếp cơ bản hằng ngày"}),
            ("paragraph", {
                "text_vi": "Thay vì nói cộc lốc, chỉ cần thay khung câu: **Could you + V, please?** (nhờ vả lịch sự), **Would you like + N / to V?** (mời mọc lịch sự), **I'm sorry for + V-ing/N** (xin lỗi chân thành).",
                "text_en": "Use polite frames for requests, offers, and apologies to sound natural and respectful.",
            }),
            ("example", {"text": "Could you open the window, please? — Sure, no problem.", "translation_vi": "Bạn mở giúp mình cửa sổ nhé? — Chắc chắn rồi.", "note": "'Could you...?' lịch sự hơn 'Can you...?'."}),
            ("example", {"text": "Would you like some tea? — Yes, please. / No, thank you.", "translation_vi": "Bạn có muốn dùng chút trà không? — Vâng, làm ơn. / Không, cảm ơn bạn.", "note": "Không dùng 'Do you want...?' với khách trang trọng."}),
            ("example", {"text": "I'm sorry I'm late. — That's okay, don't worry.", "translation_vi": "Tôi xin lỗi vì đến trễ. — Không sao đâu, đừng lo.", "note": "Cặp xin lỗi và chấp nhận lời xin lỗi tự nhiên."}),
            ("common_errors", {"items": [
                {"wrong": "Do you want coffee? (nói với khách mới gặp)", "correct": "Would you like some coffee?", "explanation": "'Would you like...?' lịch sự và tinh tế hơn nhiều."},
            ]}),
            ("transfer_task", {"prompt": "Viết 1 lời nhờ đồng nghiệp gửi tài liệu (Could you...), 1 lời mời nước uống (Would you like...), và 1 câu xin lỗi khi đến trễ."}),
        ],
        "exercises": [
            {
                "code": "A1-COM-001-EX01",
                "type": "single_choice",
                "title": "Practice: Polite Offers & Requests",
                "instructions": "Chọn cách diễn đạt lịch sự nhất.",
                "questions": [
                    ("single_choice", "Cách lịch sự nhất để mời một vị khách uống trà là:", {"options": [{"id": "a", "label": "Drink tea!"}, {"id": "b", "label": "Would you like some tea?"}, {"id": "c", "label": "Give me tea."}]}, {"correct_option": "b"}, 1.0, "'Would you like some tea?' là lời mời lịch sự chuẩn mực.", "U"),
                ],
            }
        ],
    },
]
