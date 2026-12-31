"""Full B2 Grammar Expansion (14 dedicated lessons -> total 15 B2 grammar lessons)."""

GRAMMAR_B2 = [
    {
        "band": "B2", "code": "B2-GRA-002", "prereq": "B1-GRA-003", "minutes": 18,
        "title": "Past Perfect Simple vs. Past Perfect Continuous",
        "summary": "Phân biệt hoàn thành kết quả trước mốc quá khứ (had + V3) với quá trình/thời lượng kéo dài tới mốc quá khứ (had been + V-ing).",
        "objectives": ["Contrast completed prior results (had + V3) with ongoing prior duration (had been + V-ing).", "Avoid continuous forms with stative verbs in Past Perfect."],
        "rule_vi": "**Past Perfect Simple (`had + V3`)** nhấn mạnh kết quả/số lượng đã hoàn tất trước một thời điểm quá khứ. **Past Perfect Continuous (`had been + V-ing`)** nhấn mạnh quá trình kéo dài hoặc nguyên nhân có dấu hiệu rõ rệt ngay trước mốc quá khứ đó.",
        "rule_en": "Use Past Perfect Simple for prior completed outcomes/quantities and Past Perfect Continuous for prior ongoing duration or visible cause.",
        "formula": [["Simple", "S + had + V3", "She had drafted three sections before noon."], ["Continuous", "S + had been + V-ing", "She had been drafting for two hours when her laptop froze."]],
        "examples": [
            ("By Friday, the team had resolved twelve critical bugs.", "Trước thứ Sáu, nhóm đã xử lý xong 12 lỗi nghiêm trọng.", "Completed quantity -> Simple."),
            ("His eyes were tired because he had been reading dense reports all evening.", "Mắt anh ấy mỏi vì đã đọc báo cáo dày suốt tối.", "Visible side-effect of prior duration -> Continuous."),
            ("We had known each other for years before launching the company.", "Chúng tôi đã quen nhau nhiều năm trước khi mở công ty.", "'know' is stative -> Simple only."),
        ],
        "errors": [
            ("They had been owning the house for ten years before selling it.", "They had owned the house for ten years before selling it.", "Stative verb 'own' takes Simple form."),
        ],
        "transfer": "Write 2 sentences about a past milestone: one highlighting completed outputs (had + V3) and one highlighting prior effort/duration (had been + V-ing).",
        "questions": [
            ("single_choice", "The ground was soaked because it ___ heavily all night.", {"options": [{"id": "a", "label": "had been raining"}, {"id": "b", "label": "rained yesterday"}, {"id": "c", "label": "has been raining"}]}, {"correct_option": "a"}, "Visible past result ('was soaked') from continuous prior activity -> 'had been raining'."),
        ],
    },
    {
        "band": "B2", "code": "B2-GRA-003", "prereq": "A2-GRA-002", "minutes": 18,
        "title": "Future Continuous, Future Perfect & Future Perfect Continuous",
        "summary": "Diễn đạt hành động đang diễn ra tại một mốc tương lai (will be V-ing) và hoàn thành trước một mốc tương lai (will have V3 / will have been V-ing).",
        "objectives": ["Use Future Continuous for actions in progress at a future time.", "Use Future Perfect (Simple/Continuous) with 'by + future deadline'."],
        "rule_vi": "**Future Continuous (`will be + V-ing`)**: đang diễn ra tại đúng mốc tương lai (*At 9 a.m. tomorrow, I'll be presenting*). **Future Perfect (`will have + V3`)**: sẽ đã hoàn tất TRƯỚC mốc tương lai (*By December, I will have completed B2*). **Future Perfect Continuous (`will have been + V-ing`)**: nhấn mạnh tổng thời lượng tính tới mốc tương lai.",
        "rule_en": "Use Future Continuous for future-in-progress snapshots and Future Perfect (Simple/Continuous) with 'by + deadline' for completion/duration looking back from a future point.",
        "formula": [["Future Cont.", "will be + V-ing", "This time tomorrow I'll be flying to Da Nang."], ["Future Perfect", "will have + V3 (by + time)", "By June, we will have reviewed 1,000 words."]],
        "examples": [
            ("Don't call at 10 a.m.—I'll be recording my speaking test.", "Đừng gọi lúc 10 giờ sáng—lúc đó mình đang ghi âm bài nói.", "Action in progress at future timestamp."),
            ("By the end of the quarter, she will have authored twenty lessons.", "Trước cuối quý, cô ấy sẽ đã biên soạn xong 20 bài học.", "Completed before future deadline ('By...')."),
            ("Next month, I will have been studying English daily for a full year.", "Tháng tới sẽ tròn một năm tôi học tiếng Anh mỗi ngày.", "Duration measured up to a future point."),
        ],
        "errors": [
            ("By 2027, I will finish C1.", "By 2027, I will have finished C1.", "'By + future time' strongly triggers Future Perfect ('will have + V3')."),
        ],
        "transfer": "Write 3 sentences about your English journey: 1 Future Continuous (this time next week), 1 Future Perfect (by the end of this year), and 1 Future Perfect Continuous.",
        "questions": [
            ("single_choice", "By Friday afternoon, the auditors ___ every migration script.", {"options": [{"id": "a", "label": "will have verified"}, {"id": "b", "label": "will be verifying yesterday"}, {"id": "c", "label": "have verified tomorrow"}]}, {"correct_option": "a"}, "'By Friday afternoon' signals completion before a future deadline -> Future Perfect."),
        ],
    },
    {
        "band": "B2", "code": "B2-GRA-004", "prereq": "B1-GRA-002", "minutes": 18,
        "title": "Alternative Conditional Expressions (unless, provided that, as long as, in case, supposing)",
        "summary": "Nâng cấp mệnh đề điều kiện vượt ra ngoài 'if': unless (trừ khi), provided that / as long as (miễn là), in case (phòng khi).",
        "objectives": ["Distinguish 'in case' (precaution) from 'if' (condition).", "Use 'unless' without double negatives and 'provided that / as long as' for strict conditions."],
        "rule_vi": "**unless** = *if ... not* (đi với động từ khẳng định!). **provided (that) / as long as** = *miễn là, với điều kiện là*. **in case** = *phòng khi* (làm trước để dự phòng — khác hoàn toàn với *if*!). **supposing / imagine** = *giả sử như*.",
        "rule_en": "Use unless (= if not), provided that / as long as (strict condition), and in case (precaution taken beforehand, distinct from 'if').",
        "formula": [["unless", "unless + positive verb (= if not)", "You won't retain words unless you review them."], ["in case vs. if", "in case (làm trước phòng ngừa) vs. if (chờ xảy ra mới làm)", "Save a backup in case the power fails."]],
        "examples": [
            ("Drafts remain hidden unless an admin explicitly publishes them.", "Bản nháp vẫn bị ẩn trừ khi quản trị viên xuất bản.", "'unless' + positive verb 'publishes'."),
            ("We can hit the deadline provided that no new features are added.", "Chúng ta kịp hạn chót miễn là không thêm tính năng mới.", "Strict negotiation condition."),
            ("Export your JSON archive in case you switch laptops.", "Xuất bản sao lưu JSON phòng khi bạn đổi máy tính.", "Precaution taken in advance -> 'in case'."),
        ],
        "errors": [
            ("Don't submit unless you don't check your spelling.", "Don't submit unless you check your spelling.", "'unless' already carries negative meaning—avoid double negative."),
        ],
        "transfer": "Write 3 workplace or study rules using 'unless', 'provided that', and 'in case'.",
        "questions": [
            ("single_choice", "Take an umbrella ___ it rains later.", {"options": [{"id": "a", "label": "in case"}, {"id": "b", "label": "unless"}, {"id": "c", "label": "provided that"}]}, {"correct_option": "a"}, "Taking something beforehand as precaution -> 'in case'."),
            ("single_choice", "We cannot publish the audio ___ the license is verified.", {"options": [{"id": "a", "label": "unless"}, {"id": "b", "label": "in case"}, {"id": "c", "label": "supposing"}]}, {"correct_option": "a"}, "'if the license is not verified' -> 'unless'."),
        ],
    },
    {
        "band": "B2", "code": "B2-GRA-005", "prereq": "B1-GRA-005", "minutes": 18,
        "title": "Impersonal & Reporting Passive (It is believed that... / is said to have...)",
        "summary": "Dùng hai cấu trúc bị động tường thuật trang trọng trong báo cáo và báo chí: It is thought that... và Subject + is believed to + V / to have V3.",
        "objectives": ["Transform active reporting claims into both impersonal ('It is...') and personal ('S is said to...') passive structures.", "Choose 'to + V' (present/general) vs. 'to have + V3' (past event)."],
        "rule_vi": "Để tường thuật quan điểm khách quan trong báo cáo/học thuật, dùng 2 mẫu: (1) **It is + believed/reported/estimated + that + clause**; (2) **Subject + is/are + believed/said/thought + to-V** (việc hiện tại) hoặc **to have + V3** (việc đã xảy ra ở quá khứ).",
        "rule_en": "Use 'It is believed that...' or 'Subject is believed to + V / to have + V3' to report claims objectively in academic and news prose.",
        "formula": [["Impersonal", "It is reported/believed that + S + V", "It is estimated that 70% review daily."], ["Personal (present/past)", "S + is said to V / to have V3", "Spaced retrieval is known to boost recall. / He is believed to have left."]],
        "examples": [
            ("It is widely believed that active output accelerates fluency.", "Người ta tin rộng rãi rằng sản sinh chủ động tăng tốc độ lưu loát.", "Impersonal reporting passive."),
            ("Active recall is known to outperform passive re-reading.", "Chủ động truy xuất được biết là vượt trội hơn đọc lại thụ động.", "General truth -> 'is known to outperform'."),
            ("The outage is thought to have resulted from a missing index.", "Sự cố được cho là bắt nguồn từ việc thiếu chỉ mục.", "Past cause -> perfect infinitive 'to have resulted'."),
        ],
        "errors": [
            ("It is believing that the market will grow.", "It is believed that the market will grow.", "Phải dùng quá khứ phân từ bị động 'believed'."),
        ],
        "transfer": "Rewrite 'Researchers believe that sleep consolidates memory' in both impersonal and personal reporting passive forms.",
        "questions": [
            ("single_choice", "The manuscript is thought ___ in the 18th century.", {"options": [{"id": "a", "label": "to write"}, {"id": "b", "label": "to have been written"}, {"id": "c", "label": "that it was written"}]}, {"correct_option": "b"}, "Past passive event after 'is thought' -> 'to have been written'."),
        ],
    },
    {
        "band": "B2", "code": "B2-GRA-006", "prereq": "B1-GRA-005", "minutes": 16,
        "title": "Causative 'have / get something done' & make / let / get someone to",
        "summary": "Diễn tả việc thuê/nhờ người khác làm gì cho mình (have/get + O + V3) và phân biệt make/let + V-base với get + to-V.",
        "objectives": ["Form causative 'have/get + object + V3' across tenses.", "Distinguish bare infinitive after 'make/let' from 'to-infinitive' after 'get/allow'."],
        "rule_vi": "**have / get + vật + V3** = nhờ/thuê dịch vụ làm gì (*I had my laptop repaired*), hoặc gặp sự cố ngoài ý muốn (*He had his phone stolen*). Phân biệt sai khiến chủ động: **make / let + người + V-base** (không 'to'), còn **get + người + to-V** (có 'to').",
        "rule_en": "Use 'have/get + object + V3' when arranging a service or experiencing an event; use bare infinitive after make/let and to-infinitive after get.",
        "formula": [["Dịch vụ / Bị động", "have/get + object + V3", "We got the audio edited."], ["Sai khiến người", "make/let + person + V-base | get + person + to-V", "They let us test it. / I got him to review it."]],
        "examples": [
            ("We had our database security audited before launch.", "Chúng tôi đã thuê kiểm toán bảo mật CSDL trước khi ra mắt.", "have + object + V3."),
            ("Clear explanations make learners feel confident.", "Giải thích rõ giúp người học cảm thấy tự tin.", "make + object + bare verb 'feel'."),
            ("She finally got the team to agree on a shared schema.", "Cuối cùng cô ấy đã thuyết phục được nhóm thống nhất schema chung.", "get + person + 'to-V'."),
        ],
        "errors": [
            ("I cut my hair at the salon yesterday. (ý: thuê thợ cắt)", "I had my hair cut at the salon yesterday.", "'I cut my hair' nghĩa là bạn tự cầm kéo cắt!"),
            ("The coach made us to repeat it.", "The coach made us repeat it.", "Active 'make' takes bare infinitive (no 'to')."),
        ],
        "transfer": "Write 3 sentences: 1 service you had done recently, 1 with 'let + person + V', and 1 with 'get + person + to-V'.",
        "questions": [
            ("single_choice", "Before the trip, I need to ___ my passport renewed.", {"options": [{"id": "a", "label": "make"}, {"id": "b", "label": "have"}, {"id": "c", "label": "do"}]}, {"correct_option": "b"}, "Causative service structure: 'have/get + object + V3'."),
            ("single_choice", "Our workflow lets editors ___ drafts safely before publishing.", {"options": [{"id": "a", "label": "preview"}, {"id": "b", "label": "to preview"}, {"id": "c", "label": "previewing"}]}, {"correct_option": "a"}, "'let + object + bare infinitive' ('preview')."),
        ],
    },
    {
        "band": "B2", "code": "B2-GRA-007", "prereq": "B1-GRA-006", "minutes": 18,
        "title": "Advanced Reporting Verb Patterns (suggest, advise, warn, deny, accuse of, insist on)",
        "summary": "Thay 'said/told' đơn điệu bằng động từ tường thuật sắc nét đúng khuôn ngữ pháp (V-ing, to-V, prep + V-ing, that-clause).",
        "objectives": ["Group reporting verbs accurately by syntactic pattern (to-V, obj + to-V, V-ing, prep + V-ing).", "Avoid the frequent error 'suggest someone to do'."],
        "rule_vi": "4 khuôn động từ tường thuật B2 bắt buộc nhớ: (1) **+ to-V**: *agree, offer, promise, refuse, threaten*; (2) **+ person + to-V**: *advise, encourage, persuade, remind, warn*; (3) **+ V-ing**: *admit, deny, recommend, suggest*; (4) **+ prep + V-ing**: *apologize for, insist on, accuse someone of, congratulate someone on*.",
        "rule_en": "Master the four reporting verb frames (to-V, object + to-V, V-ing, and preposition + V-ing) to replace repetitive 'said/told'.",
        "formula": [["V + V-ing", "suggest, recommend, admit, deny", "She suggested moving the call."], ["V + obj + to-V", "advise, warn, remind, persuade", "He warned us not to skip QA."], ["V + prep + V-ing", "insist on, apologize for, accuse of", "They insisted on verifying backups."]],
        "examples": [
            ("The lead advised us to run the migration in staging first.", "Trưởng nhóm khuyên chúng tôi chạy migration trên staging trước.", "advise + object + to-V."),
            ("He denied deleting the shared spreadsheet.", "Anh ấy phủ nhận đã xóa bảng tính dùng chung.", "deny + V-ing."),
            ("She insisted on keeping user audio strictly private.", "Cô ấy kiên quyết giữ âm thanh người dùng hoàn toàn riêng tư.", "insist on + V-ing."),
        ],
        "errors": [
            ("I suggest you to review this chapter.", "I suggest reviewing this chapter. / I suggest that you review this chapter.", "'suggest' NEVER takes 'object + to-V'."),
        ],
        "transfer": "Report 4 realistic workplace remarks using 'suggested', 'warned', 'denied', and 'insisted on'.",
        "questions": [
            ("single_choice", "The security reviewer warned the team ___ secrets in frontend code.", {"options": [{"id": "a", "label": "not to store"}, {"id": "b", "label": "to not storing"}, {"id": "c", "label": "don't store"}]}, {"correct_option": "a"}, "'warn + object + not to-V'."),
            ("single_choice", "Which sentence is grammatically accurate?", {"options": [{"id": "a", "label": "She suggested me to take a break."}, {"id": "b", "label": "She suggested taking a break."}, {"id": "c", "label": "She suggested to take me a break."}]}, {"correct_option": "b"}, "'suggest + V-ing' (or 'suggest that S + V')."),
        ],
    },
    {
        "band": "B2", "code": "B2-GRA-008", "prereq": "B1-GRA-007", "minutes": 18,
        "title": "Modal Perfects for Past Deduction, Regret & Criticism (should have, needn't have, must have)",
        "summary": "Đánh giá và suy luận về quá khứ bằng modal + have + V3, đặc biệt phân biệt needn't have V3 vs. didn't need to V.",
        "objectives": ["Use should(n't) have + V3 for past regret/criticism and must/can't/might have + V3 for past deduction.", "Contrast 'needn't have V3' (did it unnecessarily) with 'didn't need to V' (knew it was unnecessary)."],
        "rule_vi": "**should have + V3** = đáng lẽ nên làm (nhưng đã không làm); **shouldn't have + V3** = đáng lẽ không nên làm. **needn't have + V3** = lẽ ra không cần làm (nhưng *đã lỡ làm rồi*) vs. **didn't need to + V** = không cần làm (nên thường *đã không làm*). **must / can't / might have + V3** = suy luận quá khứ.",
        "rule_en": "Use should(n't) have + V3 for regret/criticism, must/can't/might have + V3 for past deduction, and needn't have + V3 for completed unnecessary actions.",
        "formula": [["Hối tiếc / Phê bình", "should(n't) have + V3", "We should have tested restore earlier."], ["Làm thừa", "needn't have + V3", "You needn't have printed 50 copies—everyone has tablets."]],
        "examples": [
            ("I should have reviewed the irregular verbs before the test.", "Đáng lẽ tôi nên ôn động từ bất quy tắc trước bài kiểm tra.", "Regret about past omission."),
            ("You needn't have worried—the migration ran smoothly.", "Bạn lẽ ra chẳng cần lo lắng—migration đã chạy êm ru.", "Worried unnecessarily in the past."),
            ("She must have practiced hard; her delivery was seamless.", "Chắc hẳn cô ấy đã luyện rất kỹ; phần trình bày mượt mà lắm.", "Strong positive past deduction."),
        ],
        "errors": [
            ("He mustn't have read the email.", "He can't have read the email.", "Strong negative past deduction always uses 'can't have + V3'."),
        ],
        "transfer": "Write 3 sentences reflecting on a past week using 'should have', 'can't have', and 'needn't have'.",
        "questions": [
            ("single_choice", "I brought an umbrella, but it stayed sunny all day—I ___ it.", {"options": [{"id": "a", "label": "needn't have brought"}, {"id": "b", "label": "mustn't have brought"}, {"id": "c", "label": "should have brought"}]}, {"correct_option": "a"}, "Action was done in the past but turned out unnecessary -> 'needn't have brought'."),
        ],
    },
    {
        "band": "B2", "code": "B2-GRA-009", "prereq": "B1-GRA-017", "minutes": 18,
        "title": "Perfect Participle Clauses (Having + V3) & Reduced Relatives",
        "summary": "Nhấn mạnh trình tự hoàn tất trước sau gọn sắc bằng 'Having + V3' (chủ động) và 'Having been + V3' (bị động).",
        "objectives": ["Use 'Having + V3' to show one action finished before the main clause action.", "Keep subjects aligned to avoid dangling modifiers."],
        "rule_vi": "**Having + V3, S + V** diễn tả hành động xảy ra và **hoàn tất trước** hành động chính (*Having verified the data, the team published the report*). Dạng bị động là **Having been + V3**. Chủ ngữ ngay sau dấu phẩy bắt buộc phải là chủ thể thực hiện hành động phân từ.",
        "rule_en": "Use 'Having + V3' (active) or 'Having been + V3' (passive) to express completed prior actions concisely with matching subjects.",
        "formula": [["Chủ động hoàn tất trước", "Having + V3, S + V", "Having reviewed the feedback, she wrote Revision 2."], ["Bị động hoàn tất trước", "Having been + V3, S + V", "Having been approved, v2 went live."]],
        "examples": [
            ("Having completed all A2 modules, Minh moved smoothly into B1.", "Sau khi hoàn thành toàn bộ học phần A2, Minh chuyển mượt sang B1.", "Perfect participle active."),
            ("Having been thoroughly audited, the curriculum was released.", "Sau khi được kiểm định kỹ lưỡng, chương trình đã được phát hành.", "Perfect participle passive."),
            ("Not knowing the local idiom, she inferred it from context.", "Do không biết thành ngữ địa phương, cô ấy suy luận từ ngữ cảnh.", "Negative participle puts 'Not' directly before V-ing."),
        ],
        "errors": [
            ("Having finished the essay, the bell rang.", "Having finished the essay, I heard the bell ring.", "The bell did not finish the essay! Match the subject immediately after the comma."),
        ],
        "transfer": "Rewrite two sequential sentences using 'Having + V3' and one passive sequence using 'Having been + V3'.",
        "questions": [
            ("single_choice", "___ the backup into a clean database, the engineer closed the ticket.", {"options": [{"id": "a", "label": "Having restored"}, {"id": "b", "label": "Restoring yesterday"}, {"id": "c", "label": "Had restored"}]}, {"correct_option": "a"}, "Completed prior active action with matching subject ('the engineer') -> 'Having restored'."),
        ],
    },
    {
        "band": "B2", "code": "B2-GRA-010", "prereq": "B2-GRA-001", "minutes": 18,
        "title": "Unreal Past Structures: wish, if only, would rather, it's high time",
        "summary": "Dùng thì quá khứ để nói về mong ước không có thật ở hiện tại (wish + V2), hối tiếc quá khứ (wish + had V3) và đề nghị gấp (it's high time + V2).",
        "objectives": ["Contrast wish + Past Simple (present wish), wish + Past Perfect (past regret), and wish + would (annoying habit).", "Use Past Simple after 'would rather + S' and 'it's (high) time + S'."],
        "rule_vi": "1) Ước trái hiện tại: **wish / if only + Past Simple** (*I wish I spoke French*). 2) Hối tiếc quá khứ: **wish / if only + Past Perfect** (*I wish I had started earlier*). 3) Phàn nàn thói quen khó chịu: **wish + S + would + V** (chủ ngữ khác nhau). 4) **It's (high) time + S + Past Simple** = đã đến lúc phải làm ngay rồi!",
        "rule_en": "Use Past Simple for present wishes and 'it's high time', Past Perfect for past regrets, and 'would' for desired changes in someone else's behavior.",
        "formula": [["Ước hiện tại", "wish / if only + Past Simple (were)", "I wish I had more quiet hours."], ["Tiếc quá khứ", "wish / if only + had + V3", "If only we had backed up sooner."], ["Nhắc gấp", "It's high time + S + Past Simple", "It's high time we updated the docs."]],
        "examples": [
            ("I wish I lived closer to a quiet park.", "Ước gì tôi sống gần một công viên yên tĩnh hơn.", "Unreal present -> Past Simple."),
            ("If only I had paid attention to IPA ten years ago!", "Giá như 10 năm trước tôi để ý tới IPA!", "Past regret -> Past Perfect."),
            ("It's high time we retired legacy workflows.", "Đã quá đến lúc ta loại bỏ các quy trình cũ kỹ rồi.", "It's high time + S + Past Simple."),
        ],
        "errors": [
            ("I wish I would know the answer.", "I wish I knew the answer.", "Don't use 'I wish I would...' for yourself or stative verbs."),
            ("I wish I didn't say that yesterday.", "I wish I hadn't said that yesterday.", "Past regret requires Past Perfect ('hadn't said')."),
        ],
        "transfer": "Write 3 sentences: 1 present wish, 1 past regret ('If only...'), and 1 urgent recommendation using 'It's high time...'.",
        "questions": [
            ("single_choice", "I wish I ___ to my mentor's advice last year.", {"options": [{"id": "a", "label": "listened"}, {"id": "b", "label": "had listened"}, {"id": "c", "label": "would listen"}]}, {"correct_option": "b"}, "Regret about a past event ('last year') requires Past Perfect ('had listened')."),
            ("single_choice", "It's high time we ___ our backup restore script.", {"options": [{"id": "a", "label": "test"}, {"id": "b", "label": "tested"}, {"id": "c", "label": "will test"}]}, {"correct_option": "b"}, "'It's high time + subject' takes Past Simple ('tested')."),
        ],
    },
    {
        "band": "B2", "code": "B2-GRA-011", "prereq": "B1-GRA-008", "minutes": 16,
        "title": "Cleft & Pseudo-Cleft Sentences for Focus (It was... that / What... is)",
        "summary": "Nhấn mạnh đúng thành phần trọng tâm của câu bằng câu chẻ It-cleft và Wh-cleft (What / All I need is...).",
        "objectives": ["Build It-clefts to spotlight a specific person, time, or reason.", "Build Wh-clefts ('What matters most is...') to foreground key takeaways."],
        "rule_vi": "**It-cleft (`It is/was + trọng tâm + that/who + ...`)** tách và chiếu đèn vào đúng 1 yếu tố cần nhấn (*It was consistency that made the difference*). **Wh-cleft (`What + S + V + is/was + trọng tâm`)** tạo nhịp dẫn mạnh vào kết luận (*What learners need is structured feedback*).",
        "rule_en": "Use It-clefts and Wh-clefts to put spotlight focus on a specific element or conclusion in writing and presentations.",
        "formula": [["It-cleft", "It is/was + FOCUS + that/who + clause", "It was the missing index that slowed queries."], ["Wh-cleft", "What + clause + is/was + FOCUS", "What I appreciate most is honest feedback."]],
        "examples": [
            ("It was spaced retrieval, not passive highlighting, that doubled retention.", "Chính truy xuất ngắt quãng, chứ không phải tô sáng thụ động, đã nhân đôi trí nhớ.", "Contrastive It-cleft."),
            ("What distinguishes B2 from B1 is precision under complexity.", "Điều phân biệt B2 với B1 là độ chính xác khi xử lý nội dung phức tạp.", "Wh-cleft opening."),
            ("All we need right now is a clean reproducible test case.", "Tất cả những gì ta cần lúc này là một ca kiểm thử tái lập sạch.", "'All + S + V + is...' variant."),
        ],
        "errors": [
            ("What I need it is more speaking practice.", "What I need is more speaking practice.", "Omit redundant 'it' after a Wh-cleft subject."),
        ],
        "transfer": "Rewrite 'Daily review improved my listening most' first as an It-cleft and then as a Wh-cleft.",
        "questions": [
            ("single_choice", "___ helped me most was recording and replaying my own voice.", {"options": [{"id": "a", "label": "That"}, {"id": "b", "label": "What"}, {"id": "c", "label": "Which"}]}, {"correct_option": "b"}, "Pseudo-cleft subject uses 'What' (= 'The thing that')."),
        ],
    },
    {
        "band": "B2", "code": "B2-GRA-012", "prereq": "B1-GRA-011", "minutes": 16,
        "title": "Ellipsis & Substitution (so, neither, do so, one/ones, not)",
        "summary": "Tránh lặp từ vụng về bằng phép thế (one/ones, do so, so/not) và lược bỏ thành phần đã rõ nghĩa.",
        "objectives": ["Use 'do so' to replace repeated verb phrases formally.", "Use 'so/not' after thinking/reporting verbs ('I hope so / I'm afraid not') and 'one/ones' for countable nouns."],
        "rule_vi": "Thay vì lặp lại cả cụm động từ dài, dùng **do so / did so / doing so** (*She asked me to revise the draft, and I did so immediately*). Thay danh từ đếm được bằng **one / ones** (*the new version and the old one*). Sau *hope, think, expect, be afraid* dùng **so / not** (*I hope so / I hope not*).",
        "rule_en": "Avoid clumsy repetition using 'do so' for verb phrases, 'one/ones' for countable nouns, and 'so/not' after verbs like think/hope/expect.",
        "formula": [["Verb phrase", "do so / did so / doing so", "We planned to test early and did so."], ["Clause substitution", "I think so / I hope not / I'm afraid not", "Will it delay launch? — I hope not."]],
        "examples": [
            ("Users may delete their recordings whenever they choose to do so.", "Người dùng có thể xóa bản ghi bất cứ khi nào họ muốn làm vậy.", "Formal substitution 'do so'."),
            ("I prefer the concise explanation to the longer one.", "Tôi thích lời giải thích súc tích hơn bản dài.", "'one' replaces singular countable 'explanation'."),
            ("Are the tests still failing? — I'm afraid so, though we found the cause.", "Bài test vẫn lỗi à? — E là vậy, dù ta đã tìm ra nguyên nhân.", "'I'm afraid so' replaces the whole affirmative clause."),
        ],
        "errors": [
            ("I don't hope so.", "I hope not.", "With 'hope', negate with 'I hope not' (never 'I don't hope so')."),
        ],
        "transfer": "Edit a repetitive paragraph by applying 'do so', 'one/ones', and 'I hope not / I believe so'.",
        "questions": [
            ("single_choice", "Will this schema change break older attempts? — ___!", {"options": [{"id": "a", "label": "I don't hope so"}, {"id": "b", "label": "I hope not"}, {"id": "c", "label": "I hope no"}]}, {"correct_option": "b"}, "Correct negative substitution after 'hope' is 'I hope not'."),
        ],
    },
    {
        "band": "B2", "code": "B2-GRA-013", "prereq": "B1-GRA-012", "minutes": 16,
        "title": "Complex Noun Phrases & Pre-/Post-Modification",
        "summary": "Xây dựng cụm danh từ giàu thông tin, gọn sắc trong báo cáo chuyên nghiệp bằng tính từ ghép và cụm giới từ/phân từ hậu bổ.",
        "objectives": ["Build hyphenated compound modifiers cleanly ('evidence-based', 'well-structured').", "Avoid over-stacking ambiguous noun strings by balancing pre- and post-modification."],
        "rule_vi": "Cụm danh từ mạnh ở B2 kết hợp **tiền bổ ngữ ghép nối bằng gạch nối** (*an evidence-based mastery model, a 20-minute daily goal* — KHÔNG thêm '-s' trong *20-minute*!) và **hậu bổ ngữ** (cụm giới từ, phân từ, mệnh đề quan hệ).",
        "rule_en": "Combine hyphenated singular compound pre-modifiers ('a 20-minute session') with crisp post-modifiers (prepositional/participle phrases) without unreadable noun pile-ups.",
        "formula": [["Compound pre-modifier", "number-singular noun / N-participle + N", "a five-year study / an evidence-based rubric"], ["Post-modifier", "head N + prep phrase / participle", "a clear roadmap for long-term fluency"]],
        "examples": [
            ("We adopted a 20-minute daily study goal.", "Chúng tôi áp dụng mục tiêu học hằng ngày 20 phút.", "Compound modifier stays singular: '20-minute' (NOT '20-minutes')."),
            ("The rubric-based evaluation framework ensures transparent scoring.", "Khung đánh giá dựa trên rubric đảm bảo chấm điểm minh bạch.", "Hyphenated modifier before head noun."),
            ("A steep rise in remote collaboration reshaped workplace English.", "Sự gia tăng mạnh trong hợp tác từ xa đã định hình lại tiếng Anh công sở.", "Balanced pre- and post-modification."),
        ],
        "errors": [
            ("a three-years project", "a three-year project", "Noun inside a hyphenated pre-modifier stays singular."),
        ],
        "transfer": "Condense 3 wordy sentences into crisp B2 complex noun phrases using hyphenated modifiers.",
        "questions": [
            ("single_choice", "We completed a ___ longitudinal pilot study.", {"options": [{"id": "a", "label": "six-months"}, {"id": "b", "label": "six-month"}, {"id": "c", "label": "six months's"}]}, {"correct_option": "b"}, "Hyphenated compound modifiers before a noun stay singular ('six-month')."),
        ],
    },
    {
        "band": "B2", "code": "B2-GRA-014", "prereq": "B1-GRA-016", "minutes": 16,
        "title": "Academic Hedging, Stance & Parallelism",
        "summary": "Giữ cấu trúc song song chuẩn xác (parallelism) trong danh sách/so sánh và dùng ngữ pháp rào đón (hedging) tăng sức thuyết phục.",
        "objectives": ["Maintain grammatical parallelism across coordinated lists and correlative pairs (not only...but also, both...and).", "Deploy modal/lexical hedging to calibrate certainty accurately."],
        "rule_vi": "**Parallelism (Song song):** các thành phần nối bằng *and, or, both...and, not only...but also, rather than* phải **cùng loại ngữ pháp** (cùng danh từ, cùng V-ing, hoặc cùng to-V). **Hedging:** dùng *tends to, appears to, may suggest, is likely to* thay vì khẳng định tuyệt đối.",
        "rule_en": "Keep coordinated elements grammatically parallel and calibrate claims with modal/adverbial hedging.",
        "formula": [["Parallelism", "V-ing, V-ing, and V-ing | not only X but also Y", "listening actively, speaking regularly, and revising carefully"], ["Hedging", "tends to / appears to / is likely to + V", "Spaced retrieval tends to double retention."]],
        "examples": [
            ("Effective learning requires reading widely, practicing aloud, and reviewing consistently.", "Học hiệu quả đòi hỏi đọc rộng, luyện nói to và ôn tập đều đặn.", "Three parallel V-ing phrases."),
            ("The new scheduler is not only deterministic but also explainable.", "Bộ lập lịch mới không chỉ xác định mà còn giải thích được.", "Parallel adjectives after 'not only... but also'."),
            ("Early pilot results appear to support our mastery threshold.", "Kết quả thí điểm ban đầu có vẻ ủng hộ ngưỡng thành thạo của chúng ta.", "Appropriate B2 hedging."),
        ],
        "errors": [
            ("She likes reading, to write essays, and speaking.", "She likes reading, writing essays, and speaking.", "All three coordinated items must share the same V-ing form."),
        ],
        "transfer": "Fix 2 faulty-parallelism sentences and write 2 hedged claims about language learning.",
        "questions": [
            ("single_choice", "Which sentence maintains clean grammatical parallelism?", {"options": [{"id": "a", "label": "The tool validates schemas, grading attempts, and to log events."}, {"id": "b", "label": "The tool validates schemas, grades attempts, and logs events."}, {"id": "c", "label": "The tool validates schemas, grades attempts, and logging events."}]}, {"correct_option": "b"}, "All three coordinated predicates share Present Simple 3rd-person form."),
        ],
    },
    {
        "band": "B2", "code": "B2-GRA-015", "prereq": "B2-GRA-013", "minutes": 16,
        "title": "Nominalisation in Reports & Formal Cohesion",
        "summary": "Chuyển mệnh đề động từ/tính từ thành cụm danh từ gọn gàng để liên kết mượt hai câu liên tiếp trong báo cáo và bài luận.",
        "objectives": ["Nominalise key verbs/adjectives to encapsulate prior ideas as cohesive themes.", "Avoid excessive nominalisation that obscures human agency or readability."],
        "rule_vi": "**Nominalisation** biến động từ/tính từ ở câu 1 thành danh từ ở đầu câu 2 để tạo mạch liên kết siêu mượt: *Users complained that audio loaded slowly. → **This delay** prompted us to optimize caching.* Tuy nhiên, không lạm dụng chuỗi 4–5 danh từ liên tiếp gây nặng nề.",
        "rule_en": "Use nominalisation to package a previous clause into a concise theme for the next sentence, while preserving clear main verbs.",
        "formula": [["Clause -> Noun", "implement → implementation | fail → failure | accurate → accuracy", "We verified the backups. This verification prevented data loss."]],
        "examples": [
            ("The team automated nightly dumps. This automation eliminated manual errors.", "Nhóm tự động hóa sao lưu hằng đêm. Việc tự động hóa này loại bỏ lỗi thủ công.", "Cohesive nominalisation bridge."),
            ("Clear rubric criteria led to a noticeable improvement in writing scores.", "Tiêu chí rubric rõ dẫn tới sự cải thiện rõ rệt về điểm viết.", "improve -> improvement."),
            ("Balanced edit: 'The implementation of automated checks reduced bugs' (clear) vs. 'The facilitation of the implementation of...' (too heavy).", "Dùng vừa đủ để sắc gọn, không phô trương.", "Style discipline."),
        ],
        "errors": [
            ("The utilization of the implementation of the verification of data occurred.", "Verifying the data prevented errors.", "Keep strong active verbs; use nominalisation purposefully."),
        ],
        "transfer": "Connect two sentences about a workplace improvement using a cohesive nominalisation ('This reduction / This improvement / This transition...').",
        "questions": [
            ("single_choice", "Sentence 1: 'Learners reviewed vocabulary every two days.' Best cohesive nominalised opener for Sentence 2:", {"options": [{"id": "a", "label": "This regular review strengthened long-term recall."}, {"id": "b", "label": "The doing of the reviewing of words happened."}, {"id": "c", "label": "Reviewing they did it."}]}, {"correct_option": "a"}, "'This regular review' encapsulates Sentence 1 concisely and smoothly."),
        ],
    },
]
