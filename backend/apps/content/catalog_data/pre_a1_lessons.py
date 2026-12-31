"""Original Pre-A1 lessons (9 topics across all 8 domains). Language policy: vi_first."""

PRE_A1_LESSONS = [
    {
        "lesson_code": "PREA1-GRA-001-L01",
        "topic_code": "PREA1-GRA-001",
        "title": "Subject Pronouns & Basic Word Order (Đại từ chủ ngữ & Trật tự câu cơ bản)",
        "summary": "Làm quen 26 chữ cái, 7 đại từ chủ ngữ (I, you, he, she, it, we, they) và cấu trúc câu đơn Subject + Verb.",
        "language_policy": "vi_first",
        "estimated_minutes": 12,
        "blocks": [
            ("heading", {"text": "1. Trật tự câu cơ bản (Subject + Verb)"}),
            ("paragraph", {
                "text_vi": "Trong tiếng Anh, hầu như mọi câu trần thuật đều phải có **Chủ ngữ (Subject)** đứng trước **Động từ (Verb)**. Khác với tiếng Việt đôi khi lược chủ ngữ ('Đang mưa'), tiếng Anh bắt buộc giữ chủ ngữ ('It is raining').",
                "text_en": "Declarative English sentences normally require an explicit Subject before the Verb.",
            }),
            ("table", {
                "headers": ["Pronoun", "IPA", "Nghĩa tiếng Việt", "Ví dụ"],
                "rows": [
                    ["I", "/aɪ/", "Tôi (luôn viết hoa)", "I study English."],
                    ["you", "/juː/", "Bạn / các bạn", "You speak clearly."],
                    ["he", "/hiː/", "Anh ấy / ông ấy", "He works here."],
                    ["she", "/ʃiː/", "Cô ấy / chị ấy", "She reads daily."],
                    ["it", "/ɪt/", "Nó (vật, thời tiết, thời gian)", "It is sunny."],
                    ["we", "/wiː/", "Chúng tôi / chúng ta", "We learn together."],
                    ["they", "/ðeɪ/", "Họ / chúng nó", "They live in Hanoi."],
                ],
            }),
            ("example", {"text": "I read every day.", "translation_vi": "Tôi đọc sách mỗi ngày.", "note": "Chữ 'I' luôn viết hoa ở mọi vị trí."}),
            ("example", {"text": "It is hot today.", "translation_vi": "Hôm nay trời nóng.", "note": "Dùng chủ ngữ giả 'It' cho thời tiết."}),
            ("example", {"text": "They listen carefully.", "translation_vi": "Họ lắng nghe cẩn thận.", "note": "'They' dùng cho số nhiều (người hoặc vật)."}),
            ("common_errors", {"items": [
                {"wrong": "i study English.", "correct": "I study English.", "explanation": "Đại từ 'I' luôn viết hoa."},
                {"wrong": "Is very cold today.", "correct": "It is very cold today.", "explanation": "Không được bỏ chủ ngữ giả 'It'."},
                {"wrong": "My sister she lives here.", "correct": "My sister lives here.", "explanation": "Không lặp chủ ngữ bằng đại từ ngay sau danh từ."},
            ]}),
            ("transfer_task", {"prompt": "Viết 3 câu đơn giản giới thiệu bản thân hoặc gia đình, dùng 3 đại từ khác nhau (I, He/She, We/They)."}),
        ],
        "exercises": [
            {
                "code": "PREA1-GRA-001-EX01",
                "type": "single_choice",
                "title": "Practice: Subject Pronouns & Word Order",
                "instructions": "Chọn đại từ chủ ngữ và trật tự câu đúng.",
                "questions": [
                    ("single_choice", "___ is raining outside today.", {"options": [{"id": "a", "label": "He"}, {"id": "b", "label": "It"}, {"id": "c", "label": "They"}, {"id": "d", "label": "(bỏ trống)"}]}, {"correct_option": "b"}, 1.0, "Thời tiết trong tiếng Anh dùng chủ ngữ giả 'It'.", "R"),
                    ("error_correction", "Sửa đại từ viết sai trong: 'i study english.' -> Viết đúng đại từ ngôi thứ nhất:", {"placeholder": "I"}, {"accepted_answers": ["I", "I study English."]}, 1.0, "Đại từ 'I' luôn phải viết hoa.", "U"),
                    ("ordering", "Sắp xếp thành câu chuẩn Subject + Verb + Object:", {"items": ["English", "study", "We"]}, {"order": ["We", "study", "English"]}, 2.0, "Trật tự chuẩn là Subject (We) + Verb (study) + Object (English).", "A"),
                ],
            }
        ],
    },
    {
        "lesson_code": "PREA1-GRA-002-L01",
        "topic_code": "PREA1-GRA-002",
        "title": "Verb 'be' (am/is/are), This/That & Singular/Plural Nouns",
        "summary": "Dùng am/is/are để giới thiệu tên và đồ vật, phân biệt this/that và danh từ số ít/số nhiều thêm -s.",
        "language_policy": "vi_first",
        "estimated_minutes": 14,
        "blocks": [
            ("heading", {"text": "1. Động từ 'be' (am / is / are) ở câu khẳng định"}),
            ("paragraph", {
                "text_vi": "Động từ **be** có 3 dạng ở hiện tại: **I am**, **he/she/it is**, **you/we/they are**. Để chỉ đồ vật ở gần dùng **this**, ở xa dùng **that**. Danh từ đếm được số nhiều thường thêm **-s** (book → books).",
                "text_en": "Use am with I, is with singular subjects (he/she/it/this/that), and are with plural subjects.",
            }),
            ("table", {
                "headers": ["Mẫu câu", "Chức năng", "Ví dụ"],
                "rows": [
                    ["I am + tên/nghề", "Giới thiệu bản thân", "I am Lan."],
                    ["This is a + danh từ số ít", "Chỉ vật ở gần", "This is a pen."],
                    ["That is a + danh từ số ít", "Chỉ vật ở xa", "That is a desk."],
                    ["Danh từ + -s", "Số nhiều cơ bản", "two books, three pens"],
                ],
            }),
            ("example", {"text": "This is a notebook.", "translation_vi": "Đây là một quyển vở.", "note": "'This' dùng cho 1 vật ở gần người nói."}),
            ("example", {"text": "That is my teacher.", "translation_vi": "Kia là giáo viên của tôi.", "note": "'That' dùng cho 1 người/vật ở xa hơn."}),
            ("example", {"text": "We are students. We have two books.", "translation_vi": "Chúng tôi là học viên. Chúng tôi có hai quyển sách.", "note": "'We' đi với 'are' và danh từ số nhiều thêm '-s'."}),
            ("common_errors", {"items": [
                {"wrong": "This are a pen.", "correct": "This is a pen.", "explanation": "'This' là số ít nên đi với 'is'."},
                {"wrong": "I have three book.", "correct": "I have three books.", "explanation": "Số lượng từ 2 trở lên cần thêm '-s' vào danh từ."},
            ]}),
            ("transfer_task", {"prompt": "Chỉ vào 2 đồ vật gần bạn (This is...) và 2 đồ vật xa hơn (That is...), sau đó đếm 3 đồ vật số nhiều trong phòng."}),
        ],
        "exercises": [
            {
                "code": "PREA1-GRA-002-EX01",
                "type": "single_choice",
                "title": "Practice: am/is/are, This/That & Plurals",
                "instructions": "Hoàn thành các câu nhận diện đồ vật cơ bản.",
                "questions": [
                    ("single_choice", "This ___ a blue pen.", {"options": [{"id": "a", "label": "am"}, {"id": "b", "label": "is"}, {"id": "c", "label": "are"}]}, {"correct_option": "b"}, 1.0, "'This' là số ít nên đi với 'is'.", "R"),
                    ("fill_blank", "I have four ___ (book).", {"placeholder": "dạng số nhiều"}, {"accepted_answers": ["books"]}, 1.0, "Số nhiều của 'book' là 'books'.", "U"),
                    ("single_choice", "We ___ in the classroom.", {"options": [{"id": "a", "label": "am"}, {"id": "b", "label": "is"}, {"id": "c", "label": "are"}]}, {"correct_option": "c"}, 1.0, "'We' đi với 'are'.", "R"),
                ],
            }
        ],
    },
    {
        "lesson_code": "PREA1-VOC-001-L01",
        "topic_code": "PREA1-VOC-001",
        "title": "Alphabet, Numbers 0–20 & Core Classroom Objects",
        "summary": "Học bảng chữ cái để đánh vần tên, số đếm 0–20 và từ vựng đồ vật quen thuộc.",
        "language_policy": "vi_first",
        "estimated_minutes": 14,
        "blocks": [
            ("heading", {"text": "1. Số đếm 0–20 và đồ vật lớp học cốt lõi"}),
            ("paragraph", {
                "text_vi": "Khi mới bắt đầu học tiếng Anh, 3 nhóm từ quan trọng nhất là: **đánh vần bảng chữ cái** (để đọc tên riêng), **số 0–20** (để đọc số điện thoại, số phòng, tuổi), và **đồ vật quanh bạn**.",
                "text_en": "Mastering letters, numbers 0-20, and concrete classroom objects builds immediate survival vocabulary.",
            }),
            ("table", {
                "headers": ["Nhóm", "Từ vựng trọng tâm", "Nghĩa tiếng Việt"],
                "rows": [
                    ["Numbers 0–10", "zero, one, two, three, four, five, six, seven, eight, nine, ten", "0 đến 10"],
                    ["Numbers 11–20", "eleven, twelve, thirteen, fourteen, fifteen, sixteen, seventeen, eighteen, nineteen, twenty", "11 đến 20"],
                    ["Classroom", "book, pen, pencil, desk, chair, bag, phone, door, window", "sách, bút mực, bút chì, bàn, ghế, túi, điện thoại, cửa, cửa sổ"],
                ],
            }),
            ("example", {"text": "My name is Minh: M-I-N-H.", "translation_vi": "Tên tôi là Minh: M-I-N-H.", "note": "Đọc từng tên chữ cái khi đánh vần tên."}),
            ("example", {"text": "Please open page twelve.", "translation_vi": "Vui lòng mở trang 12.", "note": "Lưu ý chính tả 'twelve' (12) và 'fifteen' (15)."}),
            ("example", {"text": "My notebook and pen are in my bag.", "translation_vi": "Quyển vở và cây bút của tôi ở trong túi.", "note": "Kết hợp từ vựng đồ vật với 'in my bag'."}),
            ("common_errors", {"items": [
                {"wrong": "fiveteen", "correct": "fifteen", "explanation": "Số 15 viết là 'fifteen', không phải 'fiveteen'."},
                {"wrong": "fourty", "correct": "forty", "explanation": "Mở rộng: số 14 là 'fourteen' (có u), nhưng 40 là 'forty' (không u)."},
            ]}),
            ("transfer_task", {"prompt": "Tự đánh vần họ tên đầy đủ của bạn bằng tiếng Anh và viết ra số tuổi, số phòng hoặc 5 đồ vật trên bàn học của bạn."}),
        ],
        "exercises": [
            {
                "code": "PREA1-VOC-001-EX01",
                "type": "matching",
                "title": "Practice: Numbers & Objects",
                "instructions": "Kiểm tra chính tả số đếm và nghĩa từ vựng đồ vật.",
                "questions": [
                    ("fill_blank", "Viết số 15 bằng chữ tiếng Anh:", {"placeholder": "15"}, {"accepted_answers": ["fifteen"]}, 1.0, "15 viết là 'fifteen'.", "R"),
                    ("matching", "Nối từ tiếng Anh với nghĩa tiếng Việt:", {"left": ["chair", "bag", "window"], "right": ["ghế", "túi xách", "cửa sổ"]}, {"pairs": {"chair": "ghế", "bag": "túi xách", "window": "cửa sổ"}}, 2.0, "chair = ghế, bag = túi xách, window = cửa sổ.", "R"),
                ],
            }
        ],
    },
    {
        "lesson_code": "PREA1-PRO-001-L01",
        "topic_code": "PREA1-PRO-001",
        "title": "Letter Names, Easily Confused Sounds & Syllable Counting",
        "summary": "Phân biệt các tên chữ cái dễ nhầm (A/E/I, G/J, B/P) và nhận diện số âm tiết trong từ tiếng Anh.",
        "language_policy": "vi_first",
        "estimated_minutes": 12,
        "blocks": [
            ("heading", {"text": "1. Nhóm chữ cái hay bị đọc nhầm & Khái niệm âm tiết (Syllable)"}),
            ("paragraph", {
                "text_vi": "Tiếng Việt mỗi chữ là 1 âm tiết, còn một từ tiếng Anh có thể có **1, 2, 3 hoặc nhiều âm tiết** (ví dụ: *pen* = 1 âm tiết, *ta-ble* = 2 âm tiết, *com-pu-ter* = 3 âm tiết). Đồng thời cần phân biệt tên chữ cái khi đánh vần: **A /eɪ/ — E /iː/ — I /aɪ/** và **G /dʒiː/ — J /dʒeɪ/**.",
                "text_en": "English words often contain multiple syllables, and letter names differ from letter sounds.",
            }),
            ("example", {"text": "A (/eɪ/) – E (/iː/) – I (/aɪ/)", "translation_vi": "Ba nguyên âm dễ nhầm nhất khi đánh vần email.", "note": "Đọc chậm và rõ từng âm đôi /eɪ/, /aɪ/."}),
            ("example", {"text": "book (1 syllable) → note-book (2 syllables) → com-pu-ter (3 syllables)", "translation_vi": "Vỗ tay theo từng nhịp để đếm âm tiết.", "note": "Mỗi âm tiết chứa một âm nguyên âm."}),
            ("example", {"text": "pen (/p/ bật hơi) vs. bag (/b/ hữu thanh)", "translation_vi": "Đặt giấy trước miệng: /p/ làm giấy rung mạnh hơn /b/.", "note": "Tập bật hơi rõ cho /p, t, k/ ở đầu từ."}),
            ("common_errors", {"items": [
                {"wrong": "Đọc chữ E là /e/ và I là /i/ như tiếng Việt", "correct": "E = /iː/, I = /aɪ/", "explanation": "Rất hay gây nhầm khi đọc mã số hoặc địa chỉ email."},
                {"wrong": "Đọc 'book' thành 2 âm tiết 'búc-cờ'", "correct": "book /bʊk/ (1 âm tiết, khép nhẹ /k/)", "explanation": "Không thêm nguyên âm thừa vào sau phụ âm cuối."},
            ]}),
            ("transfer_task", {"prompt": "Đọc to bảng chữ cái, đặc biệt lặp lại 5 lần bộ A-E-I và G-J, rồi đếm số âm tiết của: chair, teacher, student, dictionary."}),
        ],
        "exercises": [
            {
                "code": "PREA1-PRO-001-EX01",
                "type": "single_choice",
                "title": "Practice: Letters & Syllables",
                "instructions": "Chọn số âm tiết và cách đọc đúng.",
                "questions": [
                    ("single_choice", "Từ 'computer' có mấy âm tiết?", {"options": [{"id": "1", "label": "1"}, {"id": "2", "label": "2"}, {"id": "3", "label": "3"}]}, {"correct_option": "3"}, 1.0, "com-pu-ter có 3 âm tiết.", "R"),
                    ("single_choice", "Tên chữ cái 'I' khi đánh vần được phát âm là:", {"options": [{"id": "a", "label": "/iː/"}, {"id": "b", "label": "/aɪ/"}, {"id": "c", "label": "/eɪ/"}]}, {"correct_option": "b"}, 1.0, "Chữ I đọc là /aɪ/ (còn E là /iː/, A là /eɪ/).", "R"),
                ],
            }
        ],
    },
    {
        "lesson_code": "PREA1-LIS-001-L01",
        "topic_code": "PREA1-LIS-001",
        "title": "Listening for Names, Numbers & Classroom Commands",
        "summary": "Nghe hiểu tên đánh vần, số cơ bản và các mệnh lệnh lớp học thông dụng (Listen, Repeat, Open, Write).",
        "language_policy": "vi_first",
        "estimated_minutes": 12,
        "blocks": [
            ("heading", {"text": "1. Mệnh lệnh lớp học & Nghe bắt từ khóa"}),
            ("paragraph", {
                "text_vi": "Ở trình độ Pre-A1, bạn chưa cần nghe hiểu mọi từ. Hãy tập trung bắt **động từ hành động** ở đầu câu mệnh lệnh (Open, Close, Listen, Repeat, Write) và **con số / chữ cái**.",
                "text_en": "Focus on imperative action verbs and key numbers or spelled letters.",
            }),
            ("example", {"text": "Listen and repeat after me.", "translation_vi": "Hãy nghe và lặp lại theo tôi.", "note": "Hai động từ cốt lõi: listen (nghe), repeat (lặp lại)."}),
            ("example", {"text": "Open your book to page seven.", "translation_vi": "Hãy mở sách ra trang 7.", "note": "Bắt từ khóa: Open + page 7."}),
            ("example", {"text": "Write your name on line one.", "translation_vi": "Hãy viết tên bạn vào dòng số 1.", "note": "Bắt từ khóa: Write + name + line 1."}),
            ("common_errors", {"items": [
                {"wrong": "Nhầm 'thirteen' (13) với 'thirty' (30)", "correct": "thir-TEEN (nhấn cuối, kéo dài /iːn/) vs. THIR-ty (nhấn đầu)", "explanation": "Lắng nghe trọng âm và âm cuối /n/."},
            ]}),
            ("transfer_task", {"prompt": "Vào mục Listening Studio, nghe bài tốc độ 0.75x trước rồi 1.0x để ghi lại tên và con số nghe được."}),
        ],
        "exercises": [
            {
                "code": "PREA1-LIS-001-EX01",
                "type": "matching",
                "title": "Practice: Classroom Commands",
                "instructions": "Nối mệnh lệnh nghe được với hành động tương ứng.",
                "questions": [
                    ("matching", "Nối mệnh lệnh với nghĩa:", {"left": ["Listen", "Repeat", "Close your book"], "right": ["Nghe", "Lặp lại", "Gấp sách lại"]}, {"pairs": {"Listen": "Nghe", "Repeat": "Lặp lại", "Close your book": "Gấp sách lại"}}, 2.0, "Ba mệnh lệnh lớp học cơ bản nhất.", "R"),
                ],
            }
        ],
    },
    {
        "lesson_code": "PREA1-SPE-001-L01",
        "topic_code": "PREA1-SPE-001",
        "title": "Saying Your Name & Minimal Polite Responses",
        "summary": "Luyện nói câu giới thiệu tên ngắn gọn và các câu phản hồi cơ bản rõ ràng, tự tin.",
        "language_policy": "vi_first",
        "estimated_minutes": 10,
        "blocks": [
            ("heading", {"text": "1. Khung câu nói đầu tiên của bạn"}),
            ("paragraph", {
                "text_vi": "Không cần chờ thuộc nhiều ngữ pháp mới nói. Hãy dùng ngay 4 khung câu ngắn này và đọc chậm, tách rõ từng từ: **Hello, my name is... / I am from... / Nice to meet you. / Sorry, please repeat.**",
                "text_en": "Use four short, clear starter frames to introduce yourself and ask for repetition.",
            }),
            ("example", {"text": "Hello! My name is Nam. Nice to meet you.", "translation_vi": "Xin chào! Tên tôi là Nam. Rất vui được gặp bạn.", "note": "Giữ nhịp chậm và mỉm cười khi nói."}),
            ("example", {"text": "I am from Vietnam.", "translation_vi": "Tôi đến từ Việt Nam.", "note": "Phát âm rõ âm cuối /m/ của 'from'."}),
            ("example", {"text": "Sorry, could you repeat that, please?", "translation_vi": "Xin lỗi, bạn có thể nhắc lại được không?", "note": "Câu cứu cánh hữu ích nhất cho người mới."}),
            ("common_errors", {"items": [
                {"wrong": "My name Nam.", "correct": "My name is Nam.", "explanation": "Giữ động từ 'is' giữa 'My name' và tên của bạn."},
            ]}),
            ("transfer_task", {"prompt": "Nói to 3 lần chuỗi: 'Hello! My name is [Tên bạn]. I am from [Thành phố]. Nice to meet you.'"}),
        ],
        "exercises": [
            {
                "code": "PREA1-SPE-001-EX01",
                "type": "ordering",
                "title": "Practice: Self-Introduction Frame",
                "instructions": "Sắp xếp các từ thành câu giới thiệu hoàn chỉnh.",
                "questions": [
                    ("ordering", "Sắp xếp câu chào làm quen:", {"items": ["meet", "Nice", "you", "to"]}, {"order": ["Nice", "to", "meet", "you"]}, 2.0, "Cụm giao tiếp chuẩn: Nice to meet you.", "R"),
                ],
            }
        ],
    },
    {
        "lesson_code": "PREA1-REA-001-L01",
        "topic_code": "PREA1-REA-001",
        "title": "Reading Everyday Signs, Labels & Short Words",
        "summary": "Nhận diện và hiểu ngay các biển báo công cộng quen thuộc (OPEN, CLOSED, EXIT, PUSH, PULL, NO SMOKING).",
        "language_policy": "vi_first",
        "estimated_minutes": 10,
        "blocks": [
            ("heading", {"text": "1. Biển báo tiếng Anh thực tế quanh ta"}),
            ("paragraph", {
                "text_vi": "Kỹ năng đọc ở Pre-A1 bắt đầu từ việc nhận mặt chữ nhanh các biển báo cửa hàng, sân bay, thang máy và nhãn đồ vật.",
                "text_en": "Pre-A1 reading starts with rapid recognition of everyday public signs and labels.",
            }),
            ("example", {"text": "PUSH / PULL", "translation_vi": "ĐẨY / KÉO (trên cửa kính).", "note": "Mẹo nhớ: PUSH = đẩy ra; PULL = kéo về."}),
            ("example", {"text": "ENTRANCE / EXIT", "translation_vi": "LỐI VÀO / LỐI RA.", "note": "Thường đi kèm mũi tên chỉ hướng."}),
            ("example", {"text": "OPEN 8:00 – 21:00 / CLOSED", "translation_vi": "MỞ CỬA 8:00 – 21:00 / ĐÓNG CỬA.", "note": "Kết hợp đọc chữ và đọc khung giờ."}),
            ("common_errors", {"items": [
                {"wrong": "Nhầm PUSH (đẩy) với PULL (kéo)", "correct": "PUSH = Đẩy, PULL = Kéo", "explanation": "Cần đọc kỹ 2 chữ cái cuối -SH và -LL."},
            ]}),
            ("transfer_task", {"prompt": "Tìm 5 nhãn/biển báo tiếng Anh quanh nhà hoặc trên điện thoại của bạn và ghi nghĩa tiếng Việt vào phần Notes."}),
        ],
        "exercises": [
            {
                "code": "PREA1-REA-001-EX01",
                "type": "matching",
                "title": "Practice: Public Signs",
                "instructions": "Ghép biển báo với nghĩa đúng.",
                "questions": [
                    ("matching", "Nối biển báo với nghĩa:", {"left": ["EXIT", "PUSH", "CLOSED"], "right": ["Lối ra", "Đẩy", "Đóng cửa"]}, {"pairs": {"EXIT": "Lối ra", "PUSH": "Đẩy", "CLOSED": "Đóng cửa"}}, 2.0, "EXIT = Lối ra, PUSH = Đẩy, CLOSED = Đóng cửa.", "R"),
                ],
            }
        ],
    },
    {
        "lesson_code": "PREA1-WRI-001-L01",
        "topic_code": "PREA1-WRI-001",
        "title": "Capitalization, Word Spacing & Writing Your First Profile Card",
        "summary": "Quy tắc viết hoa chữ đầu câu, tên riêng, đại từ I và tách khoảng trắng chuẩn khi viết thẻ thông tin cá nhân.",
        "language_policy": "vi_first",
        "estimated_minutes": 12,
        "blocks": [
            ("heading", {"text": "1. Ba quy tắc viết tối thiểu ở Pre-A1"}),
            ("paragraph", {
                "text_vi": "Khi viết tiếng Anh cơ bản, luôn tuân thủ 3 quy tắc vàng: (1) **Viết hoa** chữ đầu câu, tên riêng (Hanoi, Vietnam, Monday) và đại từ **I**; (2) **Một dấu cách** giữa các từ; (3) **Dấu chấm (.)** cuối câu trần thuật.",
                "text_en": "Apply three core mechanics: capitalization, single spaces between words, and end punctuation.",
            }),
            ("example", {"text": "Name: Tran Minh Anh", "translation_vi": "Tên riêng viết hoa chữ cái đầu mỗi từ.", "note": "Điền biểu mẫu quốc tế không dùng dấu thanh tiếng Việt."}),
            ("example", {"text": "City: Ho Chi Minh City, Vietnam", "translation_vi": "Tên thành phố và quốc gia viết hoa.", "note": "Có dấu phẩy ngăn cách thành phố và quốc gia."}),
            ("example", {"text": "I am a beginner. I study English.", "translation_vi": "Tôi là người mới bắt đầu. Tôi học tiếng Anh.", "note": "Mỗi câu bắt đầu chữ hoa và kết thúc dấu chấm."}),
            ("common_errors", {"items": [
                {"wrong": "my name is hoa.i live in hanoi", "correct": "My name is Hoa. I live in Hanoi.", "explanation": "Viết hoa đầu câu, tên riêng, đại từ I, có khoảng trắng sau dấu chấm và dấu chấm cuối câu."},
            ]}),
            ("transfer_task", {"prompt": "Viết 1 thẻ thông tin cá nhân gồm 3 dòng: Name, City/Country, và 1 câu ngắn bắt đầu bằng 'I am...'."}),
        ],
        "exercises": [
            {
                "code": "PREA1-WRI-001-EX01",
                "type": "error_correction",
                "title": "Practice: Capitalization & Punctuation",
                "instructions": "Kiểm tra quy tắc viết hoa và dấu câu.",
                "questions": [
                    ("true_false", "Câu sau đã viết đúng quy tắc viết hoa chưa? 'i live in hanoi.'", {}, {"correct": False}, 1.0, "Chưa đúng: cần viết hoa 'I' và 'Hanoi' -> 'I live in Hanoi.'", "U"),
                    ("error_correction", "Viết lại cho đúng chuẩn viết hoa và dấu chấm: 'my name is lan'", {"placeholder": "My name is Lan."}, {"accepted_answers": ["My name is Lan.", "My name is Lan"]}, 2.0, "Viết hoa 'My' và tên riêng 'Lan', kết thúc bằng dấu chấm.", "A"),
                ],
            }
        ],
    },
    {
        "lesson_code": "PREA1-COM-001-L01",
        "topic_code": "PREA1-COM-001",
        "title": "Greetings, Please, Thank You & Everyday Politeness",
        "summary": "Sử dụng lời chào theo buổi và 3 cụm từ lịch sự thiết yếu (Please, Thank you, Excuse me) đúng ngữ cảnh.",
        "language_policy": "vi_first",
        "estimated_minutes": 10,
        "blocks": [
            ("heading", {"text": "1. Chào hỏi và từ khóa lịch sự trong tiếng Anh"}),
            ("paragraph", {
                "text_vi": "Trong văn hóa giao tiếp tiếng Anh, **please** (làm ơn/vui lòng), **thank you** (cảm ơn), và **excuse me** (xin phép/xin lỗi để thu hút chú ý) được dùng cực kỳ thường xuyên kể cả với người quen.",
                "text_en": "Politeness markers like please, thank you, and excuse me are essential in daily English interaction.",
            }),
            ("example", {"text": "Good morning! One coffee, please.", "translation_vi": "Chào buổi sáng! Cho tôi một ly cà phê nhé.", "note": "Thêm 'please' cuối câu biến câu gọi món thành lịch sự."}),
            ("example", {"text": "Thank you very much! — You're welcome.", "translation_vi": "Cảm ơn bạn rất nhiều! — Không có gì đâu.", "note": "Cặp đáp lời cảm ơn chuẩn mực."}),
            ("example", {"text": "Excuse me, where is the exit?", "translation_vi": "Xin lỗi (làm phiền), lối ra ở đâu ạ?", "note": "Dùng 'Excuse me' trước khi hỏi người lạ, không dùng 'Sorry' để mở đầu câu hỏi đường."}),
            ("common_errors", {"items": [
                {"wrong": "Give me water.", "correct": "Water, please. / Can I have some water, please?", "explanation": "Câu mệnh lệnh trần 'Give me...' nghe khá cộc lốc trong tiếng Anh."},
            ]}),
            ("transfer_task", {"prompt": "Thực hành 2 tình huống: (1) Gọi đồ uống có dùng 'please', (2) Nhờ người lạ chỉ lối ra bắt đầu bằng 'Excuse me'."}),
        ],
        "exercises": [
            {
                "code": "PREA1-COM-001-EX01",
                "type": "single_choice",
                "title": "Practice: Polite Formulas",
                "instructions": "Chọn cách nói lịch sự phù hợp tình huống.",
                "questions": [
                    ("single_choice", "Bạn muốn hỏi đường một người lạ. Bạn nên mở đầu bằng:", {"options": [{"id": "a", "label": "Excuse me,"}, {"id": "b", "label": "You're welcome,"}, {"id": "c", "label": "Goodbye,"}]}, {"correct_option": "a"}, 1.0, "'Excuse me' dùng để xin phép thu hút sự chú ý lịch sự.", "U"),
                    ("single_choice", "Khi ai đó nói 'Thank you!', bạn đáp lại lịch sự là:", {"options": [{"id": "a", "label": "Please."}, {"id": "b", "label": "You're welcome."}, {"id": "c", "label": "Good night."}]}, {"correct_option": "b"}, 1.0, "'You're welcome' là cách đáp lại lời cảm ơn chuẩn mực.", "R"),
                ],
            }
        ],
    },
]
