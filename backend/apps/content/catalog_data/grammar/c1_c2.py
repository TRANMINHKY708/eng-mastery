"""Full C1 & C2 Grammar Expansion (12 C1 + 9 C2 = 21 dedicated lessons -> total 13 C1 + 10 C2 grammar lessons)."""

GRAMMAR_C1_C2 = [
    # ==================== C1 (12 dedicated lessons -> total 13 C1 grammar) ====================
    {
        "band": "C1", "code": "C1-GRA-002", "prereq": "B2-GRA-002", "minutes": 20,
        "title": "Fine-Grained Aspect & Stative-Dynamic Reinterpretation",
        "summary": "Sắc thái thể tiếp diễn với động từ trạng thái (be being, be thinking, be seeing, be having) và hiện tại tiếp diễn biểu đạt thái độ/thay đổi dần.",
        "objectives": [
            "Reinterpret traditionally stative verbs in progressive aspect to express temporary behavior, active consideration, or ongoing change.",
            "Distinguish neutral permanent states from deliberate, tentative, or evaluative progressive uses.",
        ],
        "rule_vi": "Ở trình độ C1, ranh giới động từ trạng thái (stative) và hành động (dynamic) mang tính ngữ nghĩa chứ không cứng nhắc. Dùng dạng tiếp diễn với *be, think, see, feel, have, expect, wonder* để biểu đạt: (1) hành vi tạm thời có chủ ý (*He is being unusually diplomatic*); (2) thái độ rào đón lịch sự (*I was wondering whether...*); (3) quá trình đang chuyển biến (*More teams are seeing the value of...*).",
        "rule_en": "At C1, progressive aspect with traditionally stative verbs signals deliberate temporary behavior ('is being'), active mental processing ('am thinking of'), polite tentativeness ('was hoping'), or evolving perception ('am finding it easier').",
        "formula": [
            ["Temporary behavior", "be + being + adjective (controllable)", "She is being remarkably patient with the auditors."],
            ["Polite tentativeness", "was/were + wondering/hoping/thinking", "I was wondering if we could revisit the budget."],
            ["Evolving perception", "am/is/are + finding/seeing/realizing", "Learners are increasingly seeing why spaced recall works."],
        ],
        "examples": [
            ("You're being overly cautious—the data already supports a pilot launch.", "Bạn đang tỏ ra quá thận trọng rồi—dữ liệu đã đủ ủng hộ chạy thử nghiệm.", "Deliberate temporary stance, not permanent personality."),
            ("We're seeing a measurable drop in error rates since revising the syllabus.", "Chúng tôi đang chứng kiến mức giảm lỗi rõ rệt kể từ khi chỉnh giáo trình.", "Ongoing empirical trend -> progressive 'see'."),
            ("I was hoping you might spare ten minutes to review the C1 rubric.", "Tôi đang hy vọng bạn có thể dành 10 phút xem qua thang chấm C1.", "Past progressive softens the request pragmatically."),
        ],
        "errors": [
            ("He is being tall and intelligent.", "He is tall and intelligent.", "Chỉ dùng 'be being' với tính từ chỉ hành vi có thể kiểm soát tạm thời, không dùng cho đặc điểm cố định."),
            ("I am knowing the answer since yesterday.", "I have known the answer since yesterday.", "'know' vẫn giữ nghĩa trạng thái nhận thức, không chuyển sang tiếp diễn."),
        ],
        "transfer": "Write 3 C1-level sentences: one using 'be being + adj' for temporary conduct, one using past continuous for a diplomatic request, and one describing an evolving workplace trend with a reinterpreted verb.",
        "questions": [
            ("single_choice", "I don't recognize him today—he ___ uncharacteristically evasive during the Q&A.", {"options": [{"id": "a", "label": "is being"}, {"id": "b", "label": "is knowing"}, {"id": "c", "label": "has been tall"}]}, {"correct_option": "a"}, "Controllable temporary behavior ('evasive') allows 'is being'."),
            ("single_choice", "Which sentence uses progressive aspect appropriately for polite tentativeness?", {"options": [{"id": "a", "label": "I was wondering whether we might postpone the review."}, {"id": "b", "label": "I am owning two copies of the manual."}, {"id": "c", "label": "She is resembling her mentor closely."}]}, {"correct_option": "a"}, "'I was wondering whether...' is a standard C1 hedging frame."),
        ],
    },
    {
        "band": "C1", "code": "C1-GRA-003", "prereq": "B2-GRA-014", "minutes": 20,
        "title": "Pragmatic & Nuanced Modality (would, shall, needn't have, dare, be bound to)",
        "summary": "Sắc thái động từ khuyết thiếu nâng cao: 'would' chỉ thói quen đặc trưng/từ chối ngoan cố, 'needn't have V3' vs. 'didn't need to', và bán khuyết thiếu diễn đạt xác suất.",
        "objectives": [
            "Contrast 'needn't have + V3' (done unnecessarily) with 'didn't need to + V' (unnecessary, usually not done).",
            "Deploy 'would' for characteristic behavior/refusal, 'shall' for formal/legal stipulation, and 'be bound/liable/apt to' for epistemic probability.",
        ],
        "rule_vi": "**needn't have + V3** = *đã làm rồi nhưng hóa ra không cần* (nhấn mạnh sự dư thừa), khác với **didn't need to + V** = *không cần làm* (thường là đã không làm). **would** còn dùng cho đặc trưng cố hữu (*He would say that!*) hoặc sự từ chối ngoan cố ở quá khứ (*The script wouldn't compile*). Trong văn bản pháp lý/quy chuẩn, **shall** diễn đạt nghĩa vụ ràng buộc (*The vendor shall notify users within 24 hours*).",
        "rule_en": "Distinguish 'needn't have V3' (performed unnecessarily) from 'didn't need to V', and master pragmatic 'would' (characteristic tendency/past refusal), legal 'shall', and semi-modals ('be bound to', 'be liable to').",
        "formula": [
            ["Unnecessary past action", "needn't have + V3 vs. didn't need to + V", "You needn't have printed 50 copies—everyone has tablets."],
            ["Stubborn refusal / tendency", "wouldn't + V / stressed 'would'", "The legacy server simply wouldn't accept TLS 1.3."],
            ["Semi-modal probability", "be bound to / be liable to / be apt to", "Unreviewed shortcuts are liable to introduce regressions."],
        ],
        "examples": [
            ("You needn't have translated the appendix; the board reads English fluently.", "Bạn vốn không cần dịch phụ lục đâu; hội đồng đọc tiếng Anh trôi chảy.", "Action was already completed, unnecessarily."),
            ("Despite repeated restarts, the migration script wouldn't release the lock.", "Dù khởi động lại nhiều lần, script di trú nhất quyết không nhả khóa.", "Past inanimate 'refusal' -> 'wouldn't'."),
            ("Without clear acceptance criteria, scope creep is bound to derail the sprint.", "Không có tiêu chí nghiệm thu rõ, việc phình phạm vi chắc chắn sẽ làm trật nhịp sprint.", "'be bound to' expresses near-certain inference."),
        ],
        "errors": [
            ("We needn't have to bring laptops because rooms had desktops.", "We didn't need to bring laptops because rooms had desktops.", "Không ghép 'needn't' với 'have to'; dùng 'didn't need to + V' hoặc 'needn't have + V3'."),
        ],
        "transfer": "Write 3 sentences: one contrasting 'needn't have V3' with 'didn't need to', one using past 'wouldn't' for a technical refusal, and one using 'be liable to' or 'be bound to'.",
        "questions": [
            ("single_choice", "I brought my passport to the domestic flight check-in, only to realize my ID was enough. I ___ it.", {"options": [{"id": "a", "label": "needn't have brought"}, {"id": "b", "label": "mustn't have brought"}, {"id": "c", "label": "couldn't bring"}]}, {"correct_option": "a"}, "Done unnecessarily in hindsight -> 'needn't have + V3'."),
            ("single_choice", "In formal compliance contracts, which modal expresses binding obligation?", {"options": [{"id": "a", "label": "The processor shall retain audit logs for 365 days."}, {"id": "b", "label": "The processor might as well retain audit logs."}, {"id": "c", "label": "The processor needn't retain audit logs."}]}, {"correct_option": "a"}, "Formal legal/specification 'shall' encodes binding obligation."),
        ],
    },
    {
        "band": "C1", "code": "C1-GRA-004", "prereq": "C1-GRA-001", "minutes": 20,
        "title": "Emphatic Inversion & Fronting (Not until, Only by, So...was, Little did)",
        "summary": "Đảo ngữ nhấn mạnh cấp độ C1: Not until / Only when (đảo ở mệnh đề chính!), So + adj + be + S + that, Such + be + N + that, và giới ngữ đảo vị trí.",
        "objectives": [
            "Apply subject-auxiliary inversion accurately in the MAIN clause after 'Not until', 'Only after', 'Only when', and 'Only by'.",
            "Use 'So + adj/adv + aux + S + that' and 'Such + be + N + that' for formal rhetorical emphasis.",
        ],
        "rule_vi": "Bẫy số 1 ở C1: Với **Not until / Only when / Only after / Only if + mệnh đề phụ**, ta **KHÔNG đảo ngữ trong mệnh đề phụ**, mà **đảo ngữ ở MỆNH ĐỀ CHÍNH** (*Not until the audit finished did we spot the leak*). Với **So + adj/adv** và **Such + noun phrase**, đảo ngữ diễn ra ngay sau cụm đầu câu (*So compelling was the evidence that the committee reversed its decision*).",
        "rule_en": "After fronted 'Not until / Only when / Only after / Only by', invert the MAIN clause (never the subordinate clause). Use 'So + adj + be/aux + S + that' and 'Such + be + NP + that' for high-register emphasis.",
        "formula": [
            ["Delayed inversion", "Not until / Only when + [sub-clause] + AUX + S + V", "Only when the logs were parsed did the bottleneck emerge."],
            ["Degree fronting", "So + adj + be + S + that / Such + be + NP + that", "Such was the demand that servers scaled within minutes."],
            ["Negative adverbial", "Little / Nowhere / Under no circumstances + AUX + S + V", "Little did the founders anticipate global adoption."],
        ],
        "examples": [
            ("Not until we ran the restore drill did we uncover the encoding mismatch.", "Mãi đến khi chạy diễn tập khôi phục chúng tôi mới phát hiện lệch mã hóa.", "Inversion happens in the main clause ('did we uncover')."),
            ("Only by testing authentic output can learners close the passive-active gap.", "Chỉ bằng cách kiểm tra sản sinh thực tế người học mới thu hẹp khoảng cách thụ động-chủ động.", "'Only by + V-ing' triggers main-clause inversion."),
            ("So meticulous was her methodology that no reviewer questioned the findings.", "Phương pháp của cô ấy tỉ mỉ đến mức không phản biện nào nghi ngờ kết quả.", "Formal degree fronting with 'So + adj + was + S'."),
        ],
        "errors": [
            ("Not until did the test fail we noticed the bug.", "Not until the test failed did we notice the bug.", "Không đảo ngữ trong mệnh đề 'Not until...'; chỉ đảo ở mệnh đề chính!"),
        ],
        "transfer": "Transform 2 neutral sentences into formal C1 emphatic versions: one using 'Not until...' and one using 'So + adj + was/were... that...'.",
        "questions": [
            ("single_choice", "Only after the peer review concluded ___ the revised edition.", {"options": [{"id": "a", "label": "did the editors publish"}, {"id": "b", "label": "the editors published"}, {"id": "c", "label": "published the editors"}]}, {"correct_option": "a"}, "'Only after + clause' triggers auxiliary inversion in the main clause."),
            ("single_choice", "___ the precision of the rubric that inter-rater agreement exceeded 92%.", {"options": [{"id": "a", "label": "Such was"}, {"id": "b", "label": "So was"}, {"id": "c", "label": "Such it was"}]}, {"correct_option": "a"}, "Noun phrase ('the precision...') pairs with 'Such was + NP + that'."),
        ],
    },
    {
        "band": "C1", "code": "C1-GRA-005", "prereq": "B2-GRA-007", "minutes": 18,
        "title": "Mandative Subjunctive & Formulaic Subjunctive Registers",
        "summary": "Thức giả định mệnh lệnh trong văn phong trang trọng/học thuật (insist/recommend/vital that + S + V-bare / be / not + V-bare) và so sánh với 'should + V'.",
        "objectives": [
            "Form the mandative subjunctive accurately (bare infinitive, 'be', 'not + bare verb') after demand/recommendation verbs, nouns, and adjectives.",
            "Choose appropriately between bare subjunctive (formal US/academic) and 'should + V' (formal UK) without tense-mismatching.",
        ],
        "rule_vi": "Sau các động từ (*insist, demand, recommend, propose, urge, stipulate*), danh từ (*requirement, proposal, recommendation*) và tính từ (*essential, imperative, vital, advisable*) + **that**, thức giả định dùng **động từ nguyên thể không 'to' cho mọi ngôi** (kể cả *he/she/it* không thêm *-s*, phủ định là **not + V-bare**, bị động là **be + V3**). Trong tiếng Anh-Anh trang trọng có thể thay bằng *should + V*.",
        "rule_en": "After triggers of demand, recommendation, or urgency ('insist, recommend, imperative, proposal + that'), the mandative subjunctive uses the bare infinitive for all persons ('that he submit', 'that data not be altered').",
        "formula": [
            ["Active subjunctive", "trigger + that + S + (not) + V-bare", "The panel recommended that she revise section three."],
            ["Passive subjunctive", "trigger + that + S + (not) + be + V3", "It is imperative that answer keys not be exposed."],
            ["UK alternative", "trigger + that + S + should + V", "We suggest that the archive should be verified weekly."],
        ],
        "examples": [
            ("The specification stipulates that every published version remain immutable.", "Đặc tả quy định rằng mọi phiên bản đã xuất bản phải giữ nguyên bất biến.", "3rd-person singular takes bare 'remain' (not 'remains')."),
            ("It is vital that the learner not rely solely on passive recognition.", "Điều thiết yếu là người học không chỉ dựa vào nhận diện thụ động.", "Negation places 'not' directly before bare verb (no 'does not')."),
            ("The committee insisted that all audio licenses be documented prior to release.", "Ủy ban khăng khăng mọi giấy phép âm thanh phải được ghi hồ sơ trước khi phát hành.", "Passive subjunctive: 'be + V3'."),
        ],
        "errors": [
            ("The auditor demanded that the report is corrected immediately.", "The auditor demanded that the report be corrected immediately.", "Thức giả định dùng 'be corrected' (hoặc 'should be corrected'), không chia 'is'."),
            ("We urge that the team doesn't skip validation.", "We urge that the team not skip validation.", "Phủ định giả định là 'not + V-bare', không dùng trợ động từ 'doesn't'."),
        ],
        "transfer": "Write 3 policy or academic recommendations using the mandative subjunctive: 1 active 3rd-person, 1 negative ('not + V'), and 1 passive ('be + V3').",
        "questions": [
            ("single_choice", "The security policy mandates that user passwords ___ stored in plain text.", {"options": [{"id": "a", "label": "not be"}, {"id": "b", "label": "are not"}, {"id": "c", "label": "don't be"}]}, {"correct_option": "a"}, "Negative passive mandative subjunctive: 'not be + V3'."),
            ("single_choice", "It is essential that each reviewer ___ independent evidence before approving.", {"options": [{"id": "a", "label": "provide"}, {"id": "b", "label": "provides"}, {"id": "c", "label": "provided"}]}, {"correct_option": "a"}, "Subjunctive uses bare infinitive 'provide' regardless of singular subject."),
        ],
    },
    {
        "band": "C1", "code": "C1-GRA-006", "prereq": "B2-GRA-010", "minutes": 20,
        "title": "Complex Participle Clauses, Nominative Absolutes & Verbless Clauses",
        "summary": "Nén câu học thuật tinh gọn bằng phân từ hoàn thành (Having been V3), cụm tuyệt đối có chủ ngữ riêng (Weather permitting / The migration completed), và mệnh đề không động từ.",
        "objectives": [
            "Construct perfect and passive participle clauses ('Having analyzed...', 'Having been verified...') with strict subject alignment.",
            "Use nominative absolutes ('With the budget approved...', 'All things considered...') and verbless clauses ('Though concise...') cleanly.",
        ],
        "rule_vi": "C1 mở rộng mệnh đề phân từ lên 3 dạng cô đọng: (1) **Perfect passive participle** (*Having been peer-reviewed, the paper...*); (2) **Nominative Absolute** — khi chủ ngữ mệnh đề phụ **khác** chủ ngữ mệnh đề chính, giữ lại chủ ngữ riêng (*The backup having passed verification, deployment proceeded* hoặc *With all tests green, we merged*); (3) **Verbless clause** — lược bỏ *S + be* sau liên từ (*When in doubt... / Albeit brief, the memo clarified...*).",
        "rule_en": "Compress formal discourse using perfect/passive participles, nominative absolutes (explicit distinct subject + participle/adjective, optionally introduced by 'with'), and verbless concessive/temporal clauses.",
        "formula": [
            ["Perfect passive", "Having been + V3, S + V", "Having been tested offline, the installer launched smoothly."],
            ["Nominative absolute", "(With) + NP + V-ing / V3 / adj, S + V", "With deadlines tightening, the team prioritized core specs."],
            ["Verbless clause", "Although / While / If / Once + adj/PP, S + V", "Once published, a lesson version becomes immutable."],
        ],
        "examples": [
            ("Having been vetted by two editors, the C1 syllabus entered production.", "Sau khi được hai biên tập viên thẩm định, giáo trình C1 được đưa vào vận hành.", "Prior passive action -> 'Having been + V3'."),
            ("With the schema locked and migrations tested, the engineers deployed without downtime.", "Khi schema đã khóa và các migration đã kiểm thử, đội kỹ sư triển khai không gián đoạn.", "Distinct subject inside 'With + NP + V3' absolute."),
            ("Albeit demanding at first, deliberate pronunciation drilling yields durable gains.", "Dù ban đầu khá thử thách, luyện phát âm có chủ đích mang lại tiến bộ bền vững.", "Verbless concessive clause ('Albeit + adjective')."),
        ],
        "errors": [
            ("Having reviewed the metrics, the dashboard needed redesign.", "Having reviewed the metrics, the team decided the dashboard needed redesign.", "Lỗi chủ ngữ treo (dangling participle): 'the dashboard' không thể tự 'review the metrics'!"),
        ],
        "transfer": "Rewrite 2 multi-clause paragraphs using: (1) a 'Having been + V3' opener and (2) a 'With + NP + participle' nominative absolute.",
        "questions": [
            ("single_choice", "___ by independent benchmarks, the model earned stakeholder approval.", {"options": [{"id": "a", "label": "Having been validated"}, {"id": "b", "label": "Having validating"}, {"id": "c", "label": "Validating"}]}, {"correct_option": "a"}, "The model received validation before earning approval -> perfect passive participle."),
            ("single_choice", "Which sentence avoids a dangling participle error?", {"options": [{"id": "a", "label": "Weather permitting, the seminar will convene outdoors."}, {"id": "b", "label": "Walking through the archive, the missing folder appeared."}, {"id": "c", "label": "Having finished the draft, the laptop battery died."}]}, {"correct_option": "a"}, "'Weather permitting' is a valid nominative absolute with its own subject."),
        ],
    },
    {
        "band": "C1", "code": "C1-GRA-007", "prereq": "B2-GRA-011", "minutes": 20,
        "title": "Information Structure: Given-Before-New, End-Weight & Extraposition",
        "summary": "Tổ chức luồng thông tin tự nhiên cấp cao: đặt thông tin cũ ở đầu câu, chuyển cụm chủ ngữ nặng về cuối bằng chủ ngữ giả 'It' (extraposition) và chọn chủ/bị động theo mạch văn.",
        "objectives": [
            "Apply Given-Before-New and End-Weight principles to make complex academic prose effortless to read.",
            "Use anticipatory 'it' extraposition ('It remains unclear whether...', 'We find it essential to...') to prevent top-heavy subjects.",
        ],
        "rule_vi": "Trong tiếng Anh học thuật C1, câu hay không chỉ đúng ngữ pháp mà còn đúng **luồng thông tin**: (1) **Given -> New** (nối chủ đề đã biết ở đầu câu, đưa thông tin mới ra cuối câu — **End-Focus**); (2) **End-Weight** (đẩy cụm mệnh đề dài/nặng về cuối câu bằng **Extraposition** với *It* chủ ngữ giả hoặc *find/consider it + adj + to-V / that-clause*).",
        "rule_en": "Structure prose around Given-Before-New flow and End-Weight: keep subjects crisp and extrapose heavy clauses using anticipatory 'it' (subject or object extraposition) so key new information lands in end-focus position.",
        "formula": [
            ["Subject extraposition", "It + V + adj/N + that-clause / to-V", "It is striking that retention doubled after spaced drills."],
            ["Object extraposition", "find/consider/make + it + adj + to-V / that", "Editors consider it mandatory to cite open licenses."],
            ["Topic chaining", "End of Sentence 1 (New) -> Subject of Sentence 2 (Given)", "...a modular catalog. This catalog powers every study track."],
        ],
        "examples": [
            ("It remains to be seen whether automated scoring can capture rhetorical irony.", "Vẫn còn phải xem liệu chấm điểm tự động có nắm bắt được mỉa mai tu từ hay không.", "Heavy 'whether'-clause extraposed to end-weight position."),
            ("Clear API contracts make it straightforward to onboard frontend contributors.", "Hợp đồng API rõ ràng giúp việc tiếp nhận lập trình viên frontend trở nên thuận lợi.", "Object extraposition requires dummy 'it' before 'straightforward'."),
            ("The audit exposed a caching bottleneck. This bottleneck was eliminated by isolating query keys.", "Cuộc kiểm toán lộ ra nút cổ chai bộ đệm. Nút cổ chai này được loại bỏ bằng cách tách khóa truy vấn.", "Passive voice intentionally preserves Given -> New cohesion."),
        ],
        "errors": [
            ("Strict rubrics make easier to grade essays consistently.", "Strict rubrics make it easier to grade essays consistently.", "Thiếu tân ngữ giả 'it' trước tính từ khi ngoại vị hóa cụm 'to-V'."),
        ],
        "transfer": "Rewrite this top-heavy sentence using extraposition and Given-Before-New flow: 'That learners who practice active recall outperform passive readers across every CEFR band is well documented.'",
        "questions": [
            ("single_choice", "Automated validators make ___ to enforce lesson quality across 140 topics.", {"options": [{"id": "a", "label": "it feasible"}, {"id": "b", "label": "feasible"}, {"id": "c", "label": "that feasible"}]}, {"correct_option": "a"}, "Object extraposition requires anticipatory 'it' ('make it feasible to...')."),
        ],
    },
    {
        "band": "C1", "code": "C1-GRA-008", "prereq": "B2-GRA-008", "minutes": 18,
        "title": "Complex Verb, Adjective & Noun Complementation",
        "summary": "Làm chủ các khung bổ ngữ tinh vi của động từ, tính từ và danh từ (prevent X from, attribute X to, averse to V-ing, the likelihood of V-ing, on the grounds that).",
        "objectives": [
            "Select accurate prepositional and clausal complements for high-register C1 verbs, adjectives, and nouns.",
            "Avoid confusing 'to' as a preposition (+ V-ing/NP) with 'to' as an infinitive marker (+ V-bare).",
        ],
        "rule_vi": "Nhiều lỗi C1 đến từ sai khung bổ ngữ (complementation), đặc biệt khi **to là giới từ** phải đi với **V-ing/danh từ**: *be committed to improving, be averse to taking risks, be tantamount to admitting, look forward to reviewing, object to changing*. Đồng thời nắm chắc danh từ trừu tượng + **that-clause** (đồng cách, không dùng *which*): *the premise that..., the likelihood that..., on the grounds that...*.",
        "rule_en": "Accurate C1 syntax depends on lexical complementation frames—especially recognizing prepositional 'to + V-ing' ('averse to', 'committed to', 'tantamount to') and appositive 'that'-clauses after abstract nouns ('the claim that', 'on the grounds that').",
        "formula": [
            ["Prepositional 'to' + V-ing", "be committed/averse/accustomed/opposed to + V-ing", "The team is committed to maintaining open provenance."],
            ["Verb + NP + prep + NP/V-ing", "attribute X to Y / refrain from V-ing / preclude X from V-ing", "We attribute the gain to consistent retrieval."],
            ["Appositive noun + that", "the assumption / contention / grounds + that + full clause", "They rejected the draft on the grounds that it lacked examples."],
        ],
        "examples": [
            ("Skipping error analysis is tantamount to leaving half the learning gains on the table.", "Bỏ qua phân tích lỗi chẳng khác nào bỏ lại một nửa hiệu quả học tập.", "'tantamount to' takes gerund 'leaving'."),
            ("The proposal was deferred on the grounds that its evidence base remained incomplete.", "Đề xuất bị hoãn với lý do cơ sở bằng chứng vẫn chưa đầy đủ.", "Appositive 'that'-clause (never 'which') explains 'grounds'."),
            ("Nothing precludes a motivated learner from progressing from A2 to B2 within a year.", "Không gì ngăn cản một người học có động lực tiến từ A2 lên B2 trong một năm.", "'preclude + object + from + V-ing'."),
        ],
        "errors": [
            ("Many professionals are averse to adopt unfamiliar workflows.", "Many professionals are averse to adopting unfamiliar workflows.", "'averse to' dùng giới từ 'to' -> phải đi với V-ing ('adopting')."),
            ("The assumption which fluency comes without output is flawed.", "The assumption that fluency comes without output is flawed.", "Mệnh đề đồng cách giải thích nội dung cho 'assumption' phải dùng 'that', không dùng 'which'."),
        ],
        "transfer": "Write 3 C1 sentences using 'committed to + V-ing', 'attribute X to Y', and 'on the grounds that...'.",
        "questions": [
            ("single_choice", "The reviewer was strongly opposed to ___ unverified statistics in the report.", {"options": [{"id": "a", "label": "including"}, {"id": "b", "label": "include"}, {"id": "c", "label": "included"}]}, {"correct_option": "a"}, "'opposed to' takes a gerund ('including')."),
            ("single_choice", "The argument rests on the premise ___ vocabulary depth predicts reading speed.", {"options": [{"id": "a", "label": "that"}, {"id": "b", "label": "which"}, {"id": "c", "label": "what"}]}, {"correct_option": "a"}, "Appositive content clause after 'premise' requires 'that'."),
        ],
    },
    {
        "band": "C1", "code": "C1-GRA-009", "prereq": "B1-GRA-016", "minutes": 18,
        "title": "Discourse Ellipsis, Pro-Forms & Cohesive Reference (so, not, do so, the former/latter)",
        "summary": "Tránh lặp từ vụng về bằng tỉnh lược ngữ ngôn và từ thay thế chuẩn học thuật: do so, if so / if not, those who, the former / the latter, và 'this + summary noun'.",
        "objectives": [
            "Replace repeated verb phrases cleanly using 'do so' and 'so/neither/nor' pro-forms.",
            "Eliminate vague standalone 'this/it' references by pairing demonstratives with shell/summary nouns ('this discrepancy', 'such constraints').",
        ],
        "rule_vi": "Để văn bản C1 mạch lạc không lặp lại máy móc: (1) Dùng **do so** thay cho cả cụm động từ hành động đã nêu (*Learners who wish to advance rapidly must review daily; those who fail to do so plateau*); (2) Dùng **if so / if not / presume so / hope not** thay mệnh đề; (3) Thay *This* đứng trơ trọi (dễ mơ hồ) bằng **This + danh từ tóm ý (shell noun)**: *This shift, This limitation, Such an approach*.",
        "rule_en": "Maintain cohesive flow across sentences via verbal pro-forms ('do so'), clausal substitution ('if so/not'), comparative 'that of / those of', and 'this/these + summary noun' instead of ambiguous bare 'this'.",
        "formula": [
            ["Verbal pro-form", "do so / doing so / done so", "If you plan to migrate data, back up the DB before doing so."],
            ["Comparative reference", "that of (singular) / those of (plural)", "Her C1 scores exceeded those of last year's cohort."],
            ["Shell-noun cohesion", "This / Such + abstract summary noun", "This bottleneck delayed release by two days."],
        ],
        "examples": [
            ("Editors must verify every citation before publishing; failure to do so blocks approval.", "Biên tập viên phải kiểm chứng mọi trích dẫn trước khi xuất bản; không làm vậy sẽ chặn duyệt.", "'do so' cleanly substitutes 'verify every citation'."),
            ("The retention curve of spaced practice clearly outperforms that of massed cramming.", "Đường cong ghi nhớ của ôn tập giãn cách vượt trội rõ rệt so với nhồi nhét dồn dập.", "'that of' replaces singular 'the retention curve of'."),
            ("Error rates spiked after the refactor. This regression prompted an immediate rollback.", "Tỷ lệ lỗi tăng vọt sau tái cấu trúc. Sự thụt lùi này buộc phải hoàn nguyên ngay.", "'This regression' is far clearer than vague bare 'This'."),
        ],
        "errors": [
            ("The vocabulary of C1 is wider than B1.", "The vocabulary of C1 is wider than that of B1.", "Phải so sánh tương xứng 'vocabulary of C1' với 'that of B1' (không so sánh từ vựng với cấp độ B1)."),
        ],
        "transfer": "Edit a 2-sentence passage to replace a repeated verb phrase with 'doing so' and replace a vague bare 'This' with 'This + summary noun'.",
        "questions": [
            ("single_choice", "The acoustic clarity of studio recordings far exceeds ___ casual smartphone memos.", {"options": [{"id": "a", "label": "that of"}, {"id": "b", "label": "those of"}, {"id": "c", "label": "it of"}]}, {"correct_option": "a"}, "Singular uncountable antecedent ('clarity') -> 'that of'."),
            ("single_choice", "Contributors are encouraged to run the test suite locally; ___ prevents CI failures.", {"options": [{"id": "a", "label": "doing so"}, {"id": "b", "label": "do it so"}, {"id": "c", "label": "making so"}]}, {"correct_option": "a"}, "'doing so' serves as a crisp gerund pro-form for the preceding action."),
        ],
    },
    {
        "band": "C1", "code": "C1-GRA-010", "prereq": "B2-GRA-013", "minutes": 18,
        "title": "Complex Academic Punctuation (Semicolons, Colons, Em-Dashes & Appositives)",
        "summary": "Dùng dấu chấm phẩy (;), dấu hai chấm (:), gạch ngang dài (—) và đồng cách ngữ chính xác để điều khiển nhịp điệu và tránh lỗi comma splice.",
        "objectives": [
            "Eliminate comma splices using semicolons, conjunctive adverbs ('; however,'), or subordination.",
            "Deploy colons for authoritative elaboration/lists and paired em-dashes for salient parenthetical emphasis.",
        ],
        "rule_vi": "**Dấu chấm phẩy (`;`)** nối 2 mệnh đề độc lập có quan hệ chặt (hoặc đi trước *however, therefore, moreover, nevertheless* kèm dấu phẩy sau đó: `...; however, ...`) và tách các mục dài vốn đã có dấu phẩy bên trong. **Dấu hai chấm (`:`)** đứng sau một mệnh đề đầy đủ để mở ra giải thích, hệ quả hoặc danh sách. **Gạch ngang dài (`—`)** tạo điểm nhấn sắc hơn dấu ngoặc đơn cho cụm giải thích xen giữa.",
        "rule_en": "Use semicolons to link closely related independent clauses (and before conjunctive adverbs like 'however'), colons after a complete clause to introduce elaboration or lists, and paired em-dashes for emphatic parentheticals.",
        "formula": [
            ["Semicolon + adverb", "Clause 1; however / therefore / moreover, Clause 2.", "Fluency matters; however, accuracy anchors credibility."],
            ["Colon elaboration", "Complete clause: explanation, proof, or list.", "One metric stood out: active recall accuracy."],
            ["Em-dash parenthetical", "Subject — emphatic aside — predicate.", "Three habits — reading, shadowing, and review — drive C1."],
        ],
        "examples": [
            ("Passive exposure builds familiarity; however, structured production builds command.", "Tiếp xúc thụ động tạo sự quen thuộc; tuy nhiên, sản sinh có cấu trúc mới tạo năng lực làm chủ.", "Fixes comma splice before 'however'."),
            ("The rubric evaluates three pillars: grammatical range, lexical precision, and discourse cohesion.", "Thang chấm đánh giá ba trụ cột: độ rộng ngữ pháp, độ chính xác từ vựng và tính liên kết diễn ngôn.", "Complete clause precedes the colon."),
            ("Our release workflow — draft, automated validation, peer review, and immutable publication — prevents broken lessons.", "Quy trình xuất bản — nháp, kiểm tra tự động, phản biện và xuất bản bất biến — ngăn ngừa bài học lỗi.", "Paired em-dashes highlight an internal list."),
        ],
        "errors": [
            ("The audio loaded quickly, however, the transcript was misaligned.", "The audio loaded quickly; however, the transcript was misaligned.", "Lỗi comma splice: không dùng dấu phẩy đơn trước 'however' khi nối 2 mệnh đề độc lập."),
            ("The course covers: grammar, vocabulary, and pragmatics.", "The course covers grammar, vocabulary, and pragmatics.", "Không đặt dấu hai chấm ngay giữa động từ ('covers') và tân ngữ của nó."),
        ],
        "transfer": "Write 3 sentences demonstrating (1) a semicolon with 'nevertheless', (2) a colon after a complete clause, and (3) paired em-dashes.",
        "questions": [
            ("single_choice", "Which sentence is punctuated correctly?", {"options": [{"id": "a", "label": "The sample size was modest; nevertheless, the effect remained statistically robust."}, {"id": "b", "label": "The sample size was modest, nevertheless, the effect remained statistically robust."}, {"id": "c", "label": "The report analyzes: retention, latency, and engagement."}]}, {"correct_option": "a"}, "Independent clauses joined with 'nevertheless' require a semicolon before and comma after."),
        ],
    },
    {
        "band": "C1", "code": "C1-GRA-011", "prereq": "C1-GRA-001", "minutes": 18,
        "title": "Register-Sensitive Syntax: Spoken Conversational vs. Academic/Formal Prose",
        "summary": "Chuyển đổi linh hoạt cùng một ý giữa ngữ pháp nói tự nhiên (phrasal verbs, ellipsis, contractions, left-dislocation) và văn viết trang trọng (nominalization, Latinate verbs, preposition fronting).",
        "objectives": [
            "Transform spoken conversational clauses into concise academic prose (and vice versa) without distorting meaning.",
            "Control nominalization judiciously so formal prose stays crisp rather than bloated.",
        ],
        "rule_vi": "C1 đòi hỏi **ý thức thanh vực (register control)**: Không đem văn nói (*What really bugs me is how they keep putting off the fix*) vào báo cáo, nhưng cũng không nói chuyện cà phê bằng danh từ hóa nặng nề (*The deferral of remediation constitutes a concern*). Ba trục chuyển đổi cốt lõi: (1) *Phrasal verbs -> single Latinate verbs* (*put off -> defer*); (2) *Clauses -> measured nominalizations* (*because costs rose sharply -> owing to the sharp escalation in costs*); (3) *Stranded vs. fronted prepositions* (*the policy we relied on -> the policy on which we relied*).",
        "rule_en": "Calibrate syntax to audience and medium: pair conversational clauses, contractions, and phrasal verbs for speech with precise verbs, disciplined nominalization, and fronted prepositions for formal academic/executive writing.",
        "formula": [
            ["Spoken -> Formal verb", "put off / look into / come up with -> defer / investigate / devise", "We need to look into the gap -> We must investigate the discrepancy."],
            ["Clause -> Nominalization", "because users dropped off -> due to user attrition", "Nominalize to package known causes as concise subjects."],
            ["Preposition placement", "the criteria we rely on (spoken) -> the criteria on which we rely (formal)", "Match preposition style to the register of the surrounding text."],
        ],
        "examples": [
            ("Spoken: 'We couldn't figure out why the numbers dropped so fast.' / Formal: 'We could not determine the cause of the rapid decline.'", "Văn nói so với văn viết trang trọng cho cùng một nội dung.", "Clear register shift across verb and nominal choice."),
            ("The framework on which this curriculum is built prioritizes verifiable mastery.", "Khung nền tảng mà chương trình này dựa trên ưu tiên năng lực làm chủ có thể kiểm chứng.", "Fronted preposition ('on which') elevates formal register."),
            ("Rapid onboarding improved retention; this improvement justified expanding the mentor team.", "Hội nhập nhanh cải thiện tỷ lệ giữ chân; sự cải thiện này biện minh cho việc mở rộng đội cố vấn.", "Disciplined nominalization links sentences cleanly."),
        ],
        "errors": [
            ("The implementation of the utilization of the facilitation of review occurred.", "The team implemented a streamlined review process.", "Lạm dụng danh từ hóa (over-nominalization) làm câu tối nghĩa và nặng nề."),
        ],
        "transfer": "Rewrite this informal note into formal executive prose: 'Lots of folks gave up halfway because the tasks got super confusing and nobody got back to them.'",
        "questions": [
            ("single_choice", "Which revision best converts 'The guys who we talked to couldn't sort out the mess' into formal professional English?", {"options": [{"id": "a", "label": "The representatives with whom we consulted were unable to resolve the issue."}, {"id": "b", "label": "The guys with whom we talked couldn't sort the mess out."}, {"id": "c", "label": "The sorting out of the mess by the guys was not happening."}]}, {"correct_option": "a"}, "Consistent formal register across vocabulary, preposition fronting, and verb choice."),
        ],
    },
    {
        "band": "C1", "code": "C1-GRA-012", "prereq": "B2-GRA-005", "minutes": 18,
        "title": "Evidential Stance, Hedging & Epistemic Qualification",
        "summary": "Diễn đạt mức độ chắc chắn học thuật chuẩn xác bằng động từ rào đón (appear to, tend to, suggest), trạng ngữ đánh giá (arguably, ostensibly, purportedly) và cấu trúc thận trọng.",
        "objectives": [
            "Calibrate epistemic strength across tentative, moderate, and strong claims using hedging verbs, modals, and stance adverbials.",
            "Distinguish neutral reporting ('demonstrates') from distancing/skeptical framing ('purports to', 'ostensibly', 'allegedly').",
        ],
        "rule_vi": "Trong viết học thuật và phản biện C1, khẳng định tuyệt đối (*proves, always, everyone*) dễ bị bác bỏ. Hãy phân tầng độ chắc chắn bằng **Hedging & Evidentiality**: (1) Động từ rào đón: *seem/appear to, tend to, indicate, suggest*; (2) Trạng từ lập trường (stance adverbials): *arguably* (có lý lẽ để cho rằng), *ostensibly* (bề ngoài có vẻ), *purportedly* (theo như lời tuyên bố — giữ khoảng cách nghi ngờ), *broadly speaking*.",
        "rule_en": "Calibrate academic claims with epistemic hedging ('appears to', 'tends to', 'suggests') and stance adverbials ('arguably', 'ostensibly', 'purportedly') to signal evidence strength and critical distance.",
        "formula": [
            ["Measured claim", "The data suggest / appear to indicate that...", "Early findings suggest that daily 15-minute drills suffice."],
            ["Critical distance", "purports to / ostensibly / allegedly", "The app ostensibly teaches C2, yet omits pragmatic feedback."],
            ["Concessive qualification", "While arguably true in X, this rarely holds in Y.", "While arguably efficient short-term, cramming erodes recall."],
        ],
        "examples": [
            ("These results would appear to corroborate earlier longitudinal studies on spaced repetition.", "Các kết quả này có vẻ củng cố các nghiên cứu dọc trước đó về lặp lại giãn cách.", "Double hedge ('would appear to') fits cautious academic reporting."),
            ("Ostensibly designed to simplify grading, the shortcut actually obscured key errors.", "Bề ngoài được thiết kế để đơn giản hóa chấm điểm, lối tắt này thực chất che khuất lỗi trọng yếu.", "'Ostensibly' signals contrast between appearance and reality."),
            ("Arguably the most decisive factor in C1 fluency is sustained collocation depth.", "Có thể lập luận rằng yếu tố quyết định nhất của độ trôi chảy C1 là chiều sâu cụm từ cố định.", "'Arguably' invites reasoned agreement without sounding dogmatic."),
        ],
        "errors": [
            ("This small pilot proves beyond doubt that all learners prefer flashcards.", "This small pilot suggests that many learners benefit from flashcards.", "Tránh khẳng định tuyệt đối hóa ('proves beyond doubt / all') từ mẫu nhỏ."),
        ],
        "transfer": "Soften this overconfident claim into calibrated C1 academic prose: 'AI tutors always replace human teachers and guarantee C2 fluency in three months.'",
        "questions": [
            ("single_choice", "Which adverb signals that a stated reason may only be a surface pretext rather than the true motive?", {"options": [{"id": "a", "label": "ostensibly"}, {"id": "b", "label": "undeniably"}, {"id": "c", "label": "empirically"}]}, {"correct_option": "a"}, "'ostensibly' means 'apparently or purportedly, though perhaps not actually'."),
        ],
    },
    {
        "band": "C1", "code": "C1-GRA-013", "prereq": "C1-GRA-006", "minutes": 18,
        "title": "Structural Ambiguity Detection & Syntactic Disambiguation",
        "summary": "Nhận diện và hóa giải các câu mơ hồ cấu trúc do gắn sai giới ngữ, đại từ mơ hồ tham chiếu, phạm vi của 'only/not', và phân từ treo.",
        "objectives": [
            "Diagnose attachment ambiguity, ambiguous pronoun reference, and misplaced scope modifiers ('only', 'not...because').",
            "Rewrite ambiguous sentences into crisp, unambiguous English suited for contracts, technical specs, and academic prose.",
        ],
        "rule_vi": "Nhiều câu đúng ngữ pháp bề mặt nhưng **mơ hồ nghĩa (structural ambiguity)**: (1) **Gắn sai cụm giới từ/phân từ** (*We reviewed the essays written by students with rubrics* — học sinh có rubric hay ta chấm bằng rubric?); (2) **Đại từ không rõ tiền ngữ** (*When the editor emailed the author, she asked for revisions* — ai hỏi?); (3) **Phạm vi phủ định/giới hạn** (*He didn't resign because of the pay* — nghỉ vì lý do khác, hay không hề nghỉ?).",
        "rule_en": "Detect and resolve structural ambiguity caused by unclear modifier attachment, competing pronoun antecedents, and ambiguous scope of 'only' or negation ('not...because').",
        "formula": [
            ["Attachment fix", "Move modifier adjacent to target noun/verb", "Using rubrics, we reviewed the students' essays."],
            ["Antecedent fix", "Repeat noun or restructure clause", "In her email to the author, the editor requested revisions."],
            ["Scope of 'only'", "Place 'only' immediately before the restricted element", "She reviewed only the C1 drafts (vs. Only she reviewed...)."],
        ],
        "examples": [
            ("Ambiguous: 'The manager told the analyst that her forecast was flawed.' -> Clear: 'The manager told the analyst, \"Your forecast is flawed.\"' / '...that the analyst's forecast was flawed.'", "Hóa giải đại từ 'her' không rõ thuộc về manager hay analyst.", "Eliminates competing antecedent ambiguity."),
            ("Ambiguous: 'We only test published lessons on Fridays.' -> Clear: 'We test only published lessons on Fridays.'", "Đặt 'only' ngay trước phần tử bị giới hạn nghĩa.", "Fixes focus-adverb scope."),
            ("Ambiguous: 'Visiting scholars can be demanding.' -> Clear: 'Hosting visiting scholars can be demanding.'", "Hóa giải cụm phân từ 'Visiting scholars' có thể hiểu 2 nghĩa.", "Clarifies whether 'visiting' is a gerund or adjective."),
        ],
        "errors": [
            ("I didn't choose the course because it was easy. (mơ hồ 2 nghĩa)", "It wasn't because it was easy that I chose the course. / Because it was easy, I decided not to choose it.", "Tách rõ phạm vi phủ định 'not' bằng câu chẻ hoặc đảo mệnh đề nguyên nhân."),
        ],
        "transfer": "Identify the two possible meanings of 'The committee discussed banning phones in meetings last week' and rewrite it unambiguously for each meaning.",
        "questions": [
            ("single_choice", "Which revision unambiguously states that the review covered exclusively the grammar module (not other modules)?", {"options": [{"id": "a", "label": "The audit examined only the grammar module."}, {"id": "b", "label": "Only the audit examined the grammar module."}, {"id": "c", "label": "The audit only examined the grammar module yesterday."}]}, {"correct_option": "a"}, "Placing 'only' directly before 'the grammar module' locks its scope cleanly."),
        ],
    },

    # ==================== C2 (9 dedicated lessons -> total 10 C2 grammar) ====================
    {
        "band": "C2", "code": "C2-GRA-002", "prereq": "C1-GRA-002", "minutes": 20,
        "title": "Stylistic Tense & Aspect: Historic Present, Tentative Past & Dramatic Shifting",
        "summary": "Sử dụng thì như công cụ tu từ và ngữ dụng bậc thầy: thì hiện tại lịch sử tạo kịch tính, quá khứ rào đón (attitudinal past), và hiện tại đơn khi phê bình tác phẩm/tư tưởng.",
        "objectives": [
            "Deploy the literary/critical present for analyzing texts, arguments, and enduring ideas while anchoring biographical facts in the past.",
            "Use attitudinal past ('Did you want...? / I thought we might...') and controlled historic present for vivid narrative immediacy.",
        ],
        "rule_vi": "Ở trình độ C2, thì không chỉ đánh dấu mốc thời gian mà còn tạo **góc nhìn tu từ**: (1) **Literary/Critical Present** — bình luận lập luận trong sách/bài báo luôn dùng hiện tại đơn (*Orwell warns that...*, *The statute stipulates...*), trong khi tiểu sử tác giả dùng quá khứ (*Orwell wrote the essay in 1946*); (2) **Historic Present** — chuyển sang hiện tại trong cao trào kể chuyện hoặc tóm tắt sử ký để kéo người nghe vào khung cảnh; (3) **Attitudinal/Tentative Past** — dùng quá khứ để tạo khoảng cách lịch sự (*Did you wish to add anything?*).",
        "rule_en": "Master rhetorical tense selection: critical present for textual analysis, historic present for dramatic immediacy, and attitudinal past for heightened social diplomacy.",
        "formula": [
            ["Critical present", "Author + present simple (textual claims) vs. past simple (historical fact)", "Although Keynes wrote in 1936, he argues a point still debated today."],
            ["Historic present", "Past setup -> Present simple/cont. at narrative climax", "Just as we're finalizing the slide deck, the projector dies."],
            ["Attitudinal past", "Did you want / I wondered if / I thought we might", "Did you want to review the appendix before we adjourn?"],
        ],
        "examples": [
            ("In Chapter 4, the author dismantles the assumption that exposure alone guarantees fluency.", "Ở Chương 4, tác giả tháo gỡ giả định rằng chỉ tiếp xúc thôi là đảm bảo lưu loát.", "Critical present treats the text's argument as timelessly active."),
            ("So there we are, five minutes before launch, and suddenly the DNS record propagates.", "Thế là chúng tôi đứng đó, 5 phút trước giờ ra mắt, và bất ngờ bản ghi DNS cập nhật.", "Historic present creates conversational vividness."),
            ("I thought we might revisit the licensing clause before signing off.", "Tôi nghĩ có lẽ ta nên xem lại điều khoản bản quyền trước khi chốt.", "Attitudinal past ('thought... might') sounds diplomatic rather than blunt."),
        ],
        "errors": [
            ("In her 1998 monograph, Smith argued that syntax is modular, and she shows in Chapter 2 that... (chuyển thì tùy tiện trong cùng khung phân tích)", "In her 1998 monograph, Smith argues that syntax is modular and demonstrates in Chapter 2 that...", "Giữ nhất quán Critical Present khi phân tích nội dung tác phẩm."),
        ],
        "transfer": "Write a 3-sentence critical commentary on a book or article combining historical past (publication context) with critical present (textual analysis).",
        "questions": [
            ("single_choice", "Which sentence handles historical context and textual critique with C2 tense consistency?", {"options": [{"id": "a", "label": "Published in 1946, the essay condemns vague bureaucratese and urges concrete prose."}, {"id": "b", "label": "Publishing in 1946, the essay condemned vague bureaucratese and will urge concrete prose."}, {"id": "c", "label": "Published in 1946, the essay was condemning vague bureaucratese yesterday."}]}, {"correct_option": "a"}, "Past participle anchors historical publication; critical present analyzes the essay's enduring argument."),
        ],
    },
    {
        "band": "C2", "code": "C2-GRA-003", "prereq": "C1-GRA-003", "minutes": 20,
        "title": "Subtle Epistemic, Deontic & Concessive Modality (may well, might as well, would have it)",
        "summary": "Sắc thái tinh tế của động từ khuyết thiếu C2: 'may well' (rất có khả năng), 'may...but' (nhượng bộ sắc bén), 'might have known', và 'can't have been / shouldn't have thought'.",
        "objectives": [
            "Use concessive 'may/might... but' and emphatic epistemic 'may/might well' with native-like precision.",
            "Interpret and produce idiomatic modal stances ('might as well', 'would have us believe', 'should think').",
        ],
        "rule_vi": "C2 khai thác các cụm modal giàu sắc thái: (1) **may/might well + V** = *rất có thể / hoàn toàn có cơ sở* (mạnh hơn *may* thường rất nhiều!); (2) **Concessive may/might... but** = *dù đúng là... nhưng* (*The prototype may look modest, but its architecture is rock-solid*); (3) **would have someone believe** = *muốn khiến ta tin một cách đáng ngờ*; (4) **might as well** = *thôi thì cũng nên / chẳng khác nào*.",
        "rule_en": "Deploy nuanced C2 modal idioms: 'may well' (strong epistemic plausibility), concessive 'may... but', skeptical 'would have us believe', and pragmatic 'might as well' / 'might have known'.",
        "formula": [
            ["Strong plausibility", "may / might well + V / have V3", "This revision may well set the benchmark for future courses."],
            ["Concessive modal", "S + may/might + V, but/yet + counter-claim", "Speed may impress initially, yet precision endures."],
            ["Skeptical framing", "would have + object + believe + that", "Critics would have us believe that grammar drills are obsolete."],
        ],
        "examples": [
            ("What looks like a minor schema shortcut today may well become a costly migration tomorrow.", "Thứ hôm nay trông như lối tắt schema nhỏ hoàn toàn có thể thành ca di trú tốn kém ngày mai.", "'may well' conveys serious probability."),
            ("He may have mastered C1 syntax on paper, yet spontaneous negotiation still trips him up.", "Anh ấy có thể đã nắm vững cú pháp C1 trên giấy, nhưng đàm phán ứng biến vẫn làm anh ấy vấp.", "Concessive 'may have + V3, yet...'."),
            ("Some marketers would have learners believe that fluency requires zero deliberate study.", "Một số nhà tiếp thị muốn người học tin rằng lưu loát không cần chút học có chủ đích nào.", "Irony/skepticism via 'would have X believe'."),
        ],
        "errors": [
            ("He may well to succeed if he stays consistent.", "He may well succeed if he stays consistent.", "'may well' vẫn là động từ khuyết thiếu -> đi trực tiếp với động từ nguyên thể không 'to'."),
        ],
        "transfer": "Write 3 C2 argumentative sentences using 'may well', concessive 'may... yet', and skeptical 'would have us believe'.",
        "questions": [
            ("single_choice", "The new curriculum ___ outlast several framework rewrites, given its clean domain boundaries.", {"options": [{"id": "a", "label": "may well"}, {"id": "b", "label": "may well to"}, {"id": "c", "label": "well may to"}]}, {"correct_option": "a"}, "'may well' + bare infinitive ('outlast') expresses strong grounded plausibility."),
        ],
    },
    {
        "band": "C2", "code": "C2-GRA-004", "prereq": "C1-GRA-001", "minutes": 20,
        "title": "Sophisticated Hypotheticals & Counterfactuals (But for, Were it not for, Had it not been for)",
        "summary": "Điều kiện phản thực nâng cao không cần 'if': But for + NP, Were it not for + NP, Had it not been for + NP, If it weren't for, và giả định lịch sự 'Were you to...'.",
        "objectives": [
            "Form counterfactual structures with 'But for', 'Were it not for', and 'Had it not been for' paired with accurate main-clause modals.",
            "Combine inverted conditionals ('Were we to...', 'Should any discrepancy arise...') seamlessly in high-level prose.",
        ],
        "rule_vi": "Để nói *Nếu không có X thì...* ở thanh vực C2, dùng 3 khung phản thực sắc sảo (luôn đi với **Cụm danh từ / V-ing**): (1) **But for + NP** (dùng được cho cả hiện tại *would V* lẫn quá khứ *would have V3*); (2) **Were it not for + NP, S + would + V** (hiện tại/tổng quát); (3) **Had it not been for + NP, S + would have + V3** (quá khứ). Kèm **Were + S + to-V** cho giả định tương lai mang tính chiến lược.",
        "rule_en": "Express high-register counterfactual dependency with 'But for + NP', 'Were it not for + NP' (present), and 'Had it not been for + NP' (past), alongside inverted strategic hypotheses ('Were the team to...').",
        "formula": [
            ["All-time counterfactual", "But for + NP, S + would (have) + V(3)", "But for automated backups, the outage would have been catastrophic."],
            ["Present counterfactual", "Were it not for + NP, S + would + V", "Were it not for strict validation, subtle errors would slip through."],
            ["Past counterfactual", "Had it not been for + NP, S + would have + V3", "Had it not been for her review, we would have missed the edge case."],
        ],
        "examples": [
            ("But for the contributor's meticulous provenance log, the audit would have stalled.", "Nếu không nhờ nhật ký nguồn gốc tỉ mỉ của cộng tác viên, cuộc kiểm toán hẳn đã đình trệ.", "'But for + NP' + past counterfactual main clause."),
            ("Were it not for spaced retrieval, learners would forget most low-frequency idioms within weeks.", "Nếu không có truy xuất giãn cách, người học hẳn sẽ quên phần lớn thành ngữ ít gặp chỉ sau vài tuần.", "Present general counterfactual."),
            ("Were the institute to adopt open benchmarks, comparability across cohorts would soar.", "Giả sử viện áp dụng chuẩn đánh giá mở, khả năng so sánh giữa các khóa hẳn sẽ tăng vọt.", "Inverted remote future conditional ('Were + S + to-V')."),
        ],
        "errors": [
            ("Had it not been for he checked the logs, we would have failed.", "Had it not been for his checking the logs, we would have failed.", "'Had it not been for' là giới ngữ -> phải theo sau bởi Cụm danh từ hoặc V-ing, không đi thẳng với mệnh đề S+V."),
        ],
        "transfer": "Write 3 C2 counterfactual sentences about technology or education using 'But for', 'Were it not for', and 'Had it not been for'.",
        "questions": [
            ("single_choice", "___ the timely rollback, the corrupted migration would have affected every active learner.", {"options": [{"id": "a", "label": "Had it not been for"}, {"id": "b", "label": "Were it not for yesterday"}, {"id": "c", "label": "If it wasn't being for"}]}, {"correct_option": "a"}, "Past counterfactual dependency with noun phrase -> 'Had it not been for'."),
            ("single_choice", "___ the committee to revise the rubric mid-term, longitudinal scores would lose comparability.", {"options": [{"id": "a", "label": "Were"}, {"id": "b", "label": "Was"}, {"id": "c", "label": "Had"}]}, {"correct_option": "a"}, "Inverted remote conditional: 'Were + subject + to-infinitive'."),
        ],
    },
    {
        "band": "C2", "code": "C2-GRA-005", "prereq": "C1-GRA-004", "minutes": 20,
        "title": "Marked Word Order, Concessive Fronting & Rhetorical Inversion",
        "summary": "Đảo trật tự có chủ đích tạo lực tu từ: Concessive fronting ('Compelling though the argument is', 'Try as they might'), locative inversion, và fronting vị ngữ.",
        "objectives": [
            "Form concessive fronting clauses ('Adj/Adv + as/though + S + V', 'Verb + as + S + may/might') cleanly.",
            "Deploy locative/directional and predicative fronting ('Central to this debate is...', 'Gone are the days when...') without breaking subject-verb agreement.",
        ],
        "rule_vi": "C2 dùng trật tự từ đánh dấu (marked word order) để tạo nhịp văn uyển chuyển và lực nhấn mạnh: (1) **Nhượng bộ đảo lên đầu**: *Adj/Adv + though/as + S + V* (*Elegant though the theory sounds, it fails in practice*) và *V-bare + as + S + might* (*Try as we might, we could not reproduce the glitch*); (2) **Đảo vị ngữ (Predicative Fronting)**: *Equally crucial is the need to...*, *At the heart of the framework lies a simple premise* (chú ý hòa hợp động từ với **chủ ngữ thật đứng sau**!).",
        "rule_en": "Use marked word order for rhetorical poise: concessive fronting ('Compelling though it seems', 'Try as they might') and predicative/locative inversion ('Central to this thesis are two claims'), keeping verb agreement locked to the post-verbal subject.",
        "formula": [
            ["Concessive Adj/Adv", "Adj / Adv + as / though + S + V, ...", "Ambitious though the roadmap appears, every phase is verifiable."],
            ["Concessive Verb", "V-bare + as + S + may / might, ...", "Search as they might, no shortcut replaced deliberate practice."],
            ["Predicative inversion", "AdjP / PP + be / lie / stand + Subject", "Crucial to long-term retention are spaced review and feedback."],
        ],
        "examples": [
            ("Persuasive though the anecdote may be, policy demands empirical corroboration.", "Dù giai thoại có sức thuyết phục đến đâu, chính sách vẫn đòi hỏi kiểm chứng thực nghiệm.", "Concessive fronting elevates formal tone."),
            ("Try as she might to simplify the clause, the legal nuance demanded precision.", "Dù cô ấy cố đơn giản hóa mệnh đề thế nào, sắc thái pháp lý vẫn đòi hỏi độ chuẩn xác.", "'Verb + as + S + might' = no matter how hard S tried."),
            ("Underlying these seemingly unrelated errors are two persistent L1 transfer habits.", "Ẩn sau những lỗi tưởng chừng rời rạc này là hai thói quen chuyển di tiếng mẹ đẻ dai dẳng.", "Plural subject ('two... habits') governs plural verb 'are'."),
        ],
        "errors": [
            ("Central to the entire curriculum is clear objectives and honest feedback.", "Central to the entire curriculum are clear objectives and honest feedback.", "Chủ ngữ thật đứng sau động từ là số nhiều ('clear objectives and honest feedback') -> phải chia 'are'."),
        ],
        "transfer": "Write 2 sentences for an editorial essay: one opening with 'Adj + though + S + V' and one using predicative inversion with a plural post-verbal subject.",
        "questions": [
            ("single_choice", "___ the deadline may seem, compromising verification would cost far more later.", {"options": [{"id": "a", "label": "Tight though"}, {"id": "b", "label": "Though tight is"}, {"id": "c", "label": "As tight is"}]}, {"correct_option": "a"}, "Concessive fronting pattern: 'Adjective + though/as + Subject + Verb'."),
            ("single_choice", "At the core of durable language acquisition ___ active recall and meaningful output.", {"options": [{"id": "a", "label": "lie"}, {"id": "b", "label": "lies"}, {"id": "c", "label": "is lying"}]}, {"correct_option": "a"}, "Compound post-verbal subject ('active recall and meaningful output') requires plural 'lie'."),
        ],
    },
    {
        "band": "C2", "code": "C2-GRA-006", "prereq": "C1-GRA-009", "minutes": 18,
        "title": "Authentic Conversational & Literary Ellipsis (Gapping, Stripping & Situational Drop)",
        "summary": "Nắm bắt và vận dụng tỉnh lược tinh tế của người bản xứ: gapping ('One team builds APIs; the other, UI'), comparative/infinitive ellipsis ('to' stranding), và tỉnh lược tình huống trong hội thoại.",
        "objectives": [
            "Use syntactic gapping and 'to'-stranding ('I'd love to, if I can') cleanly without awkward repetition.",
            "Distinguish natural conversational situational ellipsis ('Sounds good', 'Seen the notes?') from formal literary ellipsis.",
        ],
        "rule_vi": "Người bản xứ trình độ cao hiếm khi lặp lại cả cấu trúc câu. Ba dạng tỉnh lược đặc trưng C2: (1) **Gapping** trong văn phong trang trọng/súc tích — lược động từ lặp ở vế sau (*The first study examined syntax; the second, pragmatics*); (2) **Infinitive 'to' stranding** — giữ lại *to* thay cho cả cụm động từ (*She didn't intend to delay the launch, yet was forced to*); (3) **Situational ellipsis** trong hội thoại tự nhiên (*Any luck with the build? / Haven't had a chance yet*).",
        "rule_en": "Control high-level ellipsis across registers: formal gapping (omitting a repeated verb in parallel clauses), infinitive 'to'-stranding, and authentic conversational situational ellipsis.",
        "formula": [
            ["Formal gapping", "S1 + V + O1; S2, O2.", "A1 builds foundations; C2, rhetorical command."],
            ["To-stranding", "modal / verb + to (omitting repeated VP)", "We hoped to ship on Monday, though few expected us to."],
            ["Conversational drop", "(Have you) Seen the update? / (It) Makes sense.", "Natural spoken economy — never use in formal essays."],
        ],
        "examples": [
            ("The morning workshop covered acoustic phonetics; the afternoon session, connected speech.", "Buổi sáng học ngữ âm âm học; buổi chiều, lời nói nối âm.", "Comma marks the gapped verb 'covered' cleanly."),
            ("If you haven't backed up your archive yet, you really ought to.", "Nếu bạn chưa sao lưu kho dữ liệu thì thực sự nên làm ngay đi.", "Stranded 'to' stands for 'back up your archive'."),
            ("Spoken: 'Got a second to sanity-check this query?' — 'Sure, happy to.'", "Hội thoại tự nhiên với tỉnh lược tình huống và 'to'-stranding.", "Authentic idiomatic spoken ellipsis."),
        ],
        "errors": [
            ("She asked me to revise the draft, and I promised to be.", "She asked me to revise the draft, and I promised to.", "Không giữ lại 'be' thừa khi động từ gốc là hành động ('revise'); chỉ giữ 'to'."),
        ],
        "transfer": "Rewrite a repetitive two-clause comparison using formal gapping, and write a brief 2-turn natural workplace dialogue using situational ellipsis and 'to'-stranding.",
        "questions": [
            ("single_choice", "I rarely override automated checks, and even when tempted ___, I document the reason.", {"options": [{"id": "a", "label": "to"}, {"id": "b", "label": "to do it them"}, {"id": "c", "label": "to be"}]}, {"correct_option": "a"}, "Clean infinitive 'to'-stranding stands in for 'to override automated checks'."),
        ],
    },
    {
        "band": "C2", "code": "C2-GRA-007", "prereq": "C1-GRA-007", "minutes": 20,
        "title": "Syntactic Compression & Expansion: Periodic, Cumulative & Balanced Cadence",
        "summary": "Làm chủ nhịp điệu câu văn C2: câu tích lũy (cumulative) mở rộng sắc thái, câu định kỳ (periodic) dồn kịch tính về cuối, và câu cân đối (antithesis/tricolon) giàu sức thuyết phục.",
        "objectives": [
            "Vary sentence architecture intentionally between cumulative (loose), periodic (suspenseful), and balanced (parallel/antithetical) cadence.",
            "Compress sprawling clauses into tight pre-modifiers or appositives—and expand overly dense noun stacks when clarity requires it.",
        ],
        "rule_vi": "C2 không viết câu dài vì khoe ngữ pháp, mà **chọn kiến trúc câu theo hiệu ứng nhịp điệu**: (1) **Cumulative sentence** — nêu mệnh đề chính trước rồi mở rộng tầng chi tiết bằng phân từ/đồng cách; (2) **Periodic sentence** — đặt các điều kiện/nhượng bộ trước và dồn mệnh đề chính đanh thép về cuối câu; (3) **Balanced cadence** — đối xứng cấu trúc (*Not because X, but because Y*; *tricolon* ba vế song song).",
        "rule_en": "Sculpt prose rhythm by alternating cumulative sentences (main clause first, layered modifiers after), periodic sentences (suspended modifiers culminating in the main clause), and balanced parallel/antithetical cadence.",
        "formula": [
            ["Periodic (suspense)", "Subordinate/participle build-up -> decisive main clause at end.", "After months of quiet iteration, rigorous auditing, and candid critique, the product finally spoke for itself."],
            ["Cumulative (layered)", "Crisp main clause -> trailing participial/appositive detail.", "She delivered the keynote effortlessly, weaving data into narrative, anticipating objections before they surfaced."],
            ["Balanced antithesis", "Parallel mirrored syntax contrasting two ideas", "Exposure invites recognition; deliberate practice forges command."],
        ],
        "examples": [
            ("Fluency is forged not in marathon cramming sessions, but in quiet, disciplined daily encounters.", "Sự lưu loát không được tôi luyện trong những buổi nhồi nhét kiệt sức, mà trong những lần rèn giũa kỷ luật tĩnh lặng mỗi ngày.", "Balanced 'not in X, but in Y' antithesis."),
            ("Stripped of hype, anchored in open data, and tested against real learners, the syllabus proved resilient.", "Gạt bỏ thổi phồng, neo vào dữ liệu mở và kiểm thử với người học thực, giáo trình chứng minh được sức bền.", "Periodic tricolon building to a crisp 4-word main clause."),
            ("We pruned the sprawling interface, stripping away decorative widgets, surfacing the next study action at a glance.", "Chúng tôi tỉa gọn giao diện rườm rà, bỏ các widget trang trí, đưa hành động học kế tiếp ra ngay tầm mắt.", "Cumulative cadence adding concrete visual layers."),
        ],
        "errors": [
            ("The newly proposed cross-department curriculum quality assurance governance standardization initiative failed.", "The new cross-department initiative to standardize curriculum quality assurance failed.", "Cụm danh từ chồng quá nhiều tiền bổ ngữ (noun stack) làm nghẽn đọc — cần giãn mở lại bằng cụm giới từ/to-V."),
        ],
        "transfer": "Take one idea about mastering English and express it twice: once as a periodic sentence (main clause last) and once as a balanced antithesis.",
        "questions": [
            ("single_choice", "Which sentence exemplifies a periodic structure that delays the main clause for rhetorical impact?", {"options": [{"id": "a", "label": "When budgets tighten, timelines compress, and expectations rise, disciplined scope control becomes indispensable."}, {"id": "b", "label": "Disciplined scope control becomes indispensable when budgets tighten and timelines compress."}, {"id": "c", "label": "Scope control matters, and budgets tighten."}]}, {"correct_option": "a"}, "Three escalating subordinate clauses suspend completion until the final main clause."),
        ],
    },
    {
        "band": "C2", "code": "C2-GRA-008", "prereq": "B2-GRA-012", "minutes": 18,
        "title": "Nuanced Article, Determiner & Countability Shifts",
        "summary": "Sắc thái tinh vi của mạo từ và danh từ ở C2: 'a/an' với danh từ trừu tượng/tên riêng ('a quiet confidence', 'a new Vietnam'), 'the' nhấn mạnh chuẩn mực (/ðiː/), và chuyển đổi đếm được.",
        "objectives": [
            "Use 'a/an' intentionally with abstract uncountable nouns when modified ('a rare lucidity') and with proper nouns ('a more confident Hanoi').",
            "Distinguish subtle determiner contrasts ('little' vs. 'a little', 'few' vs. 'not a few', 'what little', 'no less a figure than').",
        ],
        "rule_vi": "Nhiều sắc thái C2 ẩn trong mạo từ nhỏ bé: (1) Danh từ trừu tượng vốn không đếm được sẽ nhận **a/an** khi có tính từ/mệnh đề định tính một **dạng thái cụ thể** (*She spoke with a measured calm that reassured the room*); (2) **a/an + tên riêng** diễn tả một phiên bản/giai đoạn/phẩm chất (*a transformed Europe*, *a Shakespeare for the digital age*); (3) **what little / what few** (*He invested what little spare time he had* = chút thời gian ít ỏi mà anh có).",
        "rule_en": "Control high-nuance determiner shifts: indefinite 'a/an' with modified abstract or proper nouns ('a fierce precision', 'a modernized Tokyo'), stressed iconic 'the', and 'what little / what few' restrictive quantifiers.",
        "formula": [
            ["Modified abstract", "a/an + adj + abstract noun (+ relative clause)", "The essay displays a clarity rarely seen in first drafts."],
            ["Reframed proper noun", "a/an + adj + Proper Noun", "They envisioned a greener, more walkable Saigon."],
            ["Restrictive quantifier", "what little + uncountable / what few + plural", "We salvaged what little usable audio remained."],
        ],
        "examples": [
            ("Her critique carried an understated authority that needed no raised voice.", "Lời phê bình của cô mang một uy lực điềm đạm không cần phải lớn tiếng.", "'an + adj + authority' individuates a distinct kind of authority."),
            ("What little margin for error remained vanished once the deadline moved up.", "Chút biên độ sai số ít ỏi còn sót lại đã biến mất khi hạn chót bị đẩy sớm.", "'What little' = all of the small amount that..."),
            ("There is a world of difference between knowing a rule and deploying it under pressure.", "Có cả một trời cách biệt giữa việc biết một quy tắc và vận dụng nó dưới áp lực.", "Idiomatic 'a world of difference'."),
        ],
        "errors": [
            ("She answered with calm that impressed the panel.", "She answered with a calm that impressed the panel.", "Khi danh từ trừu tượng ('calm') được định rõ bởi mệnh đề quan hệ xác định, tiếng Anh tự nhiên dùng 'a calm that...'."),
        ],
        "transfer": "Write 3 C2 sentences using: (1) 'a/an + adj + abstract noun', (2) 'a/an + adj + proper noun', and (3) 'what little' or 'what few'.",
        "questions": [
            ("single_choice", "___ spare hours she could carve out each week went straight into deliberate speaking practice.", {"options": [{"id": "a", "label": "What few"}, {"id": "b", "label": "What little"}, {"id": "c", "label": "How little"}]}, {"correct_option": "a"}, "Plural countable 'spare hours' pairs with 'What few'."),
        ],
    },
    {
        "band": "C2", "code": "C2-GRA-009", "prereq": "C1-GRA-012", "minutes": 20,
        "title": "Grammar in Irony, Litotes, Understatement & Persuasive Framing",
        "summary": "Nhận diện và vận dụng ngữ pháp trong sắc thái ngầm: nói giảm phủ định kép (litotes: 'not inconsiderable', 'hardly a triumph'), câu hỏi tu từ, và định khung thuyết phục.",
        "objectives": [
            "Form and interpret litotes ('not without merit', 'not altogether convincing', 'hardly negligible') accurately in British and international discourse.",
            "Use grammatical framing (concessive subordination, rhetorical questions, and presupposition triggers) to steer persuasive writing.",
        ],
        "rule_vi": "Trong giao tiếp và bình luận C2, ý mạnh nhất thường được nói bằng **ngữ pháp tiết chế**: (1) **Litotes (Nói giảm bằng phủ định kép)** — *not inconsiderable* (= khá lớn), *not without its merits* (= có những điểm đáng khen), *hardly an ideal outcome* (= kết quả khá tệ!); (2) **Định khung bằng mệnh đề phụ** — đặt ý của đối phương vào mệnh đề nhượng bộ *While/Albeit...* để hạ trọng số, và đặt luận điểm của bạn vào mệnh đề chính; (3) **Presupposition** — cài tiền giả định lịch sự (*How might we accelerate...?* thay vì *Should we...?*).",
        "rule_en": "Decode and craft subtle C2 rhetoric: litotes ('not inconsiderable', 'hardly negligible'), concessive subordination to background counter-claims, and understated irony in diplomatic critique.",
        "formula": [
            ["Litotes (affirming)", "not + un-/in- adjective / not without + N", "The migration demanded a not inconsiderable effort."],
            ["Understated critique", "hardly / scarcely / not altogether + positive term", "The initial rollout was not altogether seamless."],
            ["Subordination framing", "While [opponent's point], [your decisive main claim].", "While the shortcut saves an hour, it compromises long-term reliability."],
        ],
        "examples": [
            ("His contribution to the open corpus was by no means negligible.", "Đóng góp của anh cho kho ngữ liệu mở hoàn toàn không hề nhỏ chút nào.", "Litotes ('by no means negligible') = genuinely substantial."),
            ("Describing a three-hour outage as a 'minor hiccup' is perhaps a touch generous.", "Gọi sự cố sập ba tiếng là 'trục trặc nhỏ' thì có lẽ hơi hào phóng quá.", "Classic British-style ironic understatement."),
            ("While the proposal is not without merit, its timeline remains overly optimistic.", "Dù đề xuất không phải không có điểm hay, lộ trình của nó vẫn quá lạc quan.", "Diplomatic C2 critique combining litotes + concessive framing."),
        ],
        "errors": [
            ("The proposal is not without no flaws.", "The proposal is not without flaws.", "Litotes chỉ dùng 2 lớp phủ định ('not' + 'without'); thêm 'no' tạo phủ định ba bị sai ngữ pháp."),
        ],
        "transfer": "Rewrite this blunt criticism ('This draft is sloppy and completely misses the point') into two polished C2 diplomatic sentences using litotes and concessive framing.",
        "questions": [
            ("single_choice", "In diplomatic academic review, what does 'The methodology is not altogether convincing' pragmatically mean?", {"options": [{"id": "a", "label": "The methodology has serious weaknesses that undermine confidence."}, {"id": "b", "label": "The methodology is completely persuasive."}, {"id": "c", "label": "The reviewer has not read the methodology yet."}]}, {"correct_option": "a"}, "Understated litotes ('not altogether convincing') is a polite yet firm critique."),
        ],
    },
    {
        "band": "C2", "code": "C2-GRA-010", "prereq": "C1-GRA-013", "minutes": 22,
        "title": "High-Level Stylistic Editing: Faulty Parallelism, Dangling Modifiers & Reference Precision",
        "summary": "Biên tập hoàn thiện văn bản C2 như chủ bút: xử lý lỗi song song ngầm (correlative conjunctions), bổ ngữ treo tinh vi, nhất quán giọng văn và gọt bỏ từ thừa (concision).",
        "objectives": [
            "Audit and repair subtle faulty parallelism across correlative pairs ('not only...but also', 'both...and', 'rather than').",
            "Eliminate dangling modifiers, pronoun drift, and wordy syntactic filler to achieve publication-grade C2 prose.",
        ],
        "rule_vi": "Bài học tổng kết C2 rèn năng lực **tự biên tập cấp xuất bản (editorial self-editing)** trên 4 trục: (1) **Song song tuyệt đối (Strict Parallelism)** sau *not only... but also*, *either... or*, *rather than* (cùng từ loại/cấu trúc ở 2 vế); (2) **Xóa bổ ngữ treo (Dangling Modifiers)** sau cụm *When V-ing / In order to / Having V3*; (3) **Chặt chẽ tham chiếu** (không trượt ngôi *one -> they/you* tùy tiện); (4) **Tối giản thanh thoát (Concision)** (*in spite of the fact that -> although*; *is able to provide -> provides*).",
        "rule_en": "Apply publication-grade C2 editing: enforce strict correlative parallelism, anchor every opening modifier to its true grammatical agent, eliminate pronoun/register drift, and prune empty syntactic padding.",
        "formula": [
            ["Correlative parallelism", "not only + [X] + but also + [X] (matched form)", "The platform not only diagnoses gaps but also schedules review."],
            ["Modifier anchoring", "Opening phrase -> immediate grammatical agent as subject", "To ensure fairness, examiners calibrate scores blind."],
            ["Editorial concision", "due to the fact that -> because | make a decision -> decide", "Cut throat-clearing phrases while preserving precision."],
        ],
        "examples": [
            ("Faulty: 'The course aims both to sharpen syntax and building listening stamina.' -> Edited: 'The course aims both to sharpen syntax and to build listening stamina.'", "Chỉnh song song hai vế sau 'both... and'.", "Matches 'to sharpen' with 'to build'."),
            ("Faulty: 'To achieve C2 precision, subtle register shifts must be noticed.' -> Edited: 'To achieve C2 precision, writers must notice subtle register shifts.'", "Neo rõ chủ thể thực hiện 'To achieve...' ngay sau dấu phẩy.", "Eliminates dangling infinitive of purpose."),
            ("Wordy: 'In the event that a discrepancy is found to exist, prompt action should be taken.' -> Edited: 'If a discrepancy arises, act promptly.'", "Gọt bỏ cụm thừa rườm rà giữ nguyên trọn nghĩa.", "Publication-grade concision."),
        ],
        "errors": [
            ("She not only revised the grammar lessons but also the assessments were audited.", "She not only revised the grammar lessons but also audited the assessments.", "Sau 'not only' là động từ 'revised', nên sau 'but also' phải là động từ song song 'audited'."),
        ],
        "transfer": "Edit this flawed paragraph for parallelism, dangling modifiers, and concision: 'Having analyzed the survey, it was decided that learners need not only clearer feedback but also providing authentic audio is important due to the fact that listening lags behind.'",
        "questions": [
            ("single_choice", "Which sentence exhibits flawless correlative parallelism?", {"options": [{"id": "a", "label": "The framework both enforces editorial standards and preserves version immutability."}, {"id": "b", "label": "The framework both enforces editorial standards and version immutability is preserved."}, {"id": "c", "label": "The framework enforces both editorial standards and preserving version immutability."}]}, {"correct_option": "a"}, "'both + verb phrase + and + verb phrase' is strictly parallel."),
            ("single_choice", "Which revision fixes the dangling modifier in 'Having calibrated the rubric, scoring consistency improved immediately'?", {"options": [{"id": "a", "label": "Having calibrated the rubric, the reviewers achieved immediate scoring consistency."}, {"id": "b", "label": "Having calibrated the rubric, consistency was improved immediately."}, {"id": "c", "label": "Calibrating the rubric, scores improved immediately."}]}, {"correct_option": "a"}, "The grammatical subject right after the comma ('the reviewers') is the actual agent who calibrated the rubric."),
        ],
    },
]
