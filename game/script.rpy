## script.rpy — Mở đầu (3 lựa chọn lớn) & Tuyến 1 (Giọng bí ẩn ???, Khỉ Gay Yandere, Sân thượng với Jat).

label start:
    scene phòng ngủ
    show bình thường
    play music "audio/bgm_chill.mp3" fadein 0.4 loop

    a "3 giờ sáng tự dưng thấy mình quá đẹp trai"
    a "chả hiểu vì sao người đẹp trai như mình lại dell có con ghệ nào nhỉ"
    a "đời bất công vc"

    play sound "audio/pop.mp3"
    hide bình thường
    show khinh
    a "vừa nói xong"
    hide khinh
    show text1
    a "wow một em gái nhắn mình này"
    a "hahaa thời của tao đã đến"
    a "uhmmm có nên đi không nhỉ?"

    menu:
        "giúp kubet quyết định"
        "thôi bỏ đi nhìn biết lừa đảo":
            jump tinhhuong1

        "sex sex":
            jump tinhhuong2

        "nhắn lại hỏi địa chỉ cho chắc":
            jump tinhhuong5

label tinhhuong1:
    hide text1
    show text2
    a "thôi bỏ đi mà làm người"
    a "nhìn cái văn này đậm mùi bẫy vcl"
    a "thôi ngủ cho khỏe, đợi rồi sẽ có một ngày thời mình sẽ đến"
    hide text2
    jump route_jat_home

label tinhhuong2:
    hide text1
    show text3
    a "hahaa thế còn phải nghĩ"
    a "anh đến bulu đây"
    jump tinhhuong4

label tinhhuong5:
    a "em ơi cho anh xin địa chỉ nhé, anh đi cho an toàn"
    a "...ngõ vắng không đèn đường, sát bến cảng cũ"
    play sound "audio/pop.mp3"
    u "(một giọng lạ đột ngột chen thẳng vào loa điện thoại) Ping não của mày đang trễ 400ms đấy, Kubet."
    a "ĐM AI ĐẤY?! MÀY LÀ THẰNG DELL NÀO MÀ CHEN VÀO MÁY TAO?!"
    u "Xác suất cái nick đó là người thật: 0,03%%. Xác suất nó nối thẳng tới đường dây của Jat: 99,97%%."
    a "Jat?! Khoan đã... giọng mày nghe quen vcl, nhưng sao lại biết số tao?!"
    u "Không cần biết tao là ai. Cổng cảng phía đông có biến sau 15 phút nữa. Mày muốn làm con mồi hay muốn lật bàn?"

    menu:
        "kubet quyết định thế nào?"
        "nghe theo giọng lạ, vớ cây gậy lên thẳng điểm hẹn trên sân thượng tìm jat":
            $ gan += 1
            $ aram += 2
            $ co_gay = True
            hide text1
            show kubet ngau
            a "đm không biết mày là ai nhưng nhắc tới tên thằng jat thì tới công chuyện luôn. Gửi tọa độ qua đây!"
            jump route_jat_rooftop

        "kệ mẹ thằng lạ mặt, tao vẫn ra ngõ xem sao (mang thêm cây gậy phòng thân)":
            $ gan += 1
            $ aram += 1
            $ co_gay = True
            hide text1
            show text3
            a "anh đến bulu đây, mang theo cây gậy cho chắc ăn"
            jump tinhhuong4

        "tắt nguồn điện thoại, kệ mẹ thế giới rồi trùm chăn ngủ":
            hide text1
            show text2
            a "3 giờ sáng rồi, bố mày đi ngủ cho khỏe"
            jump tinhhuong3

label tinhhuong3:
    hide text2
    scene bg kubet ngu with Dissolve(0.8)
    a "zzzzzz..."
    "đêm đó kubet ngủ một giấc ngon lành tới trưa hôm sau"
    scene future with Dissolve(0.8)
    "và chuyện có ghệ thì dell bao giờ xảy ra"
    $ unlock_ending("secret_e")
    "— Hết —"
    return


## TUYẾN 1: Đêm mất ngủ -> Tín hiệu ẩn danh ??? -> Khỉ Gay Yandere -> Sân thượng với Jat ##

label route_jat_home:
    scene bg kubet ngu with Dissolve(0.5)
    a "zzzz..."
    play sound "audio/pop.mp3"
    a "ơ đm cái gì kêu đấy"
    play sound "audio/pop.mp3"
    scene phòng ngủ
    show bình thường with vpunch
    a "điện thoại tự bật loa ngoài à?! ma làm hay gì?!"

    stop music fadeout 0.5
    play music "audio/bgm_hacker.mp3" fadein 0.5 loop

    scene bg hacker with Dissolve(0.6)
    show aram bongan at center with moveinright
    u "Tín hiệu đã đồng bộ. Độ trễ 12ms. Chào buổi sáng, Kubet."
    a "(hoảng) ĐM MÀY LÀ AI?! SAO HACK ĐƯỢC MÁY TAO?!"
    u "Tên gọi là biến thừa. Điều duy nhất mày cần biết lúc này: xác suất mày sống qua 3 giờ 15 phút đang là 11,4%%."
    a "nói tiếng người đi thằng thần kinh!!"
    u "Mày vừa từ chối tin nhắn mồi nhử của Jat. Hắn không thích biến số nằm ngoài kịch bản... nên hắn đã gửi sát thủ tới thẳng nhà mày."
    u "Camera ngõ nhà mày vừa mất tín hiệu cách đây 4 giây. ĐỪNG QUAY LẠI — NHƯNG CỬA SỔ PHÍA SAU MÀY SẮP VỠ ĐẤY."

    scene phòng ngủ with vpunch
    show sợ at left
    play sound "audio/bang.mp3"
    show khigay satthu at right with moveinright
    a "ĐM CÁI LOZ GÌ THẾ?! AI ĐẠP CỬA SỔ PHÒNG TAO?!"
    k "Chào buổi đêm, Kubet."
    k "Jat ra giá 50 củ để đêm nay không còn ai thấy mặt mày nữa."
    a "khoan đã... nhìn cặp kính với cái mặt này... mày là KHỈ GAY hả?!"
    k "Đừng nhìn tao kiểu đó. Trên hợp đồng, tao là sát thủ."
    a "sát thủ cái dell gì cầm dao xông vào phòng người ta lúc 3 giờ sáng!"
    k "Nhưng... đó chỉ là lý do tao nói với thằng Jat thôi."

    hide khigay satthu
    play sound "audio/sfx_heartbeat.wav"
    play music "audio/bgm_yandere.mp3" fadein 0.4 loop
    show khigay yandere at right with vpunch
    k "Ở gần thế này... mày vẫn đẹp trai hơn cả 482 tấm ảnh tao chụp lén suốt một năm qua, Kubet ạ."
    a "HẢ?! 482 TẤM?! MÀY THEO DÕI TAO SUỐT MỘT NĂM NAY À?!"
    k "Tao biết hôm nay mày dừng lại nhìn con nhỏ bán trà đá 3,4 giây. Tao biết cả mật khẩu Wi-Fi nhà mày — và tao vừa đổi nó thành 'KhiGayYeuKubet' rồi."
    a "ĐM THẢO NÀO MẠNG LAG!! MÀY ĐIÊN THẬT RỒI KHỈ GAY ƠI!!"
    k "Điên cũng được. Tao yêu mày, Kubet — không phải trò đùa, không phải nhất thời. Chỉ cần tao giấu mày ở một nơi chỉ có hai đứa mình... sẽ chẳng còn Jat, chẳng còn con nào dám nhắn tin cho mày lúc 3 giờ sáng nữa."
    u "(rè lên từ loa điện thoại) Độ ổn định tâm lý mục tiêu: âm vô cực. Tao đang chèn xung quá tải vào trạm biến áp khu mày — cho tao 8 giây. Tự câu giờ đi."

    menu:
        "lưỡi dao chỉ cách cổ vài gang tay — kubet làm gì?"
        "nhìn thẳng vào mắt nó: 'bỏ dao xuống, thật ra tao cũng để ý mày lâu rồi'":
            $ khi_gay += 2
            $ gan += 1
            hide sợ
            show vui at left
            a "bỏ con dao xuống đi. Mày tưởng tao không biết mày lén đi theo tao cả năm nay à?"
            k "...Hả? Mày... mày để ý tao thật sao, Kubet?!"
            k "Tim tao sắp vỡ tung rồi... Đm thằng Jat đáng chết kia làm gì có tư cách ra lệnh cho tao! Nó đang đứng đợi tin trên sân thượng tòa nhà đối diện cảng đó!"
            a "(thầm nghĩ) đm liều ăn nhiều, hiệu quả thật..."
            u "(qua loa) Khá đấy. Phản ứng dopamine làm nó mất cảnh giác 6 giây. Tọa độ sân thượng đã hiện trên màn hình — chạy ngay trước khi nó đổi ý."

        "chửi thẳng mặt rồi chờ tín hiệu bí ẩn cắt điện cả khu":
            $ aram += 2
            $ khi_gay += 1
            $ co_gay = True
            hide sợ
            show cay at left
            a "đm biến thái vừa thôi, tao không đi đâu với mày hết! Ê THẰNG LẠ MẶT KIA, NGẮT ĐIỆN ĐI!!"
            k "Á... cái ánh mắt ghét bỏ đó... sao tao càng nhìn càng thấy mày quyến rũ thế hả Kubet?!"
            play sound "audio/bang.mp3"
            u "(qua loa) Cầu dao toàn phường đã sập. Góc phải sau lưng mày có cây gậy gỗ — cầm lấy và chạy lên sân thượng đối diện."
            a "đm sao mày biết trong phòng tao có cây gậy?! Mày cũng theo dõi tao à?!"
            u "Tao chỉ đọc bản vẽ nhà thôi. Đừng hỏi nhiều, chạy đi."

        "đánh vào điểm yếu: 'làm việc cho jat rồi mày được gì? đi với tao không hơn à'":
            $ khi_gay += 2
            $ aram += 1
            hide sợ
            show bình thường at left
            a "Jat trả mày 50 củ để giết tao — giết xong rồi mày ngắm ai nữa? Muốn ở cạnh tao thì dẹp hợp đồng đi."
            k "...Đúng nhỉ. Nếu mày chết, thế giới này còn ý nghĩa gì nữa?"
            k "Được. Tao bỏ kèo của Jat. Nhưng tao cảnh báo trước: từ giây này trở đi, bất kỳ ai chen vào giữa hai đứa mình, tao sẽ xử sạch."
            a "rồi rồi, giờ chỉ đường tới chỗ thằng jat đi đã!"

    jump route_jat_rooftop


label route_jat_rooftop:
    stop music fadeout 0.4
    play music "audio/bgm_boss.mp3" fadein 0.5 loop
    scene bg santhuong with Dissolve(0.8)

    if co_gay or gan >= 1:
        show kubet ngau at left with moveinleft
    else:
        show bình thường at left with moveinleft

    a "gió lạnh vcl... mùi nước biển từ dưới cảng bốc lên nồng nặc"
    u "(qua tai nghe) Nhịp tim mày đang 128 lần/phút. Phía trước 15 mét có một nguồn nhiệt đứng yên dưới mưa."

    show jat binhthuong at right with moveinright
    j "Chà... cuối cùng nhân vật chính cũng chịu xuất hiện."
    j "Tao cứ tưởng đêm nay mày sẽ nằm ngủ ngon lành như mọi kẻ tầm thường khác chứ, Kubet."
    a "Jat!! Đm tao biết ngay sau mấy cái tin nhắn rác 3 giờ sáng chỉ có cái bản mặt chó của mày!"
    j "Nặng lời thế? Nhờ tao mà đêm nay mày mới thấy mình còn sống đấy."
    j "Mày nhớ hồi xưa không? Lúc nào mày cũng đứng trên cao cười cợt, phá hỏng mọi thứ tao dựng lên rồi quay lưng đi như chẳng có chuyện gì."
    j "Cái thế giới này cần một kẻ như tao... để nhắc cho mày nhớ rằng sự hoàn hảo của mày chỉ là trò cười!"
    j "Mà khoan... thằng sát thủ tao cử tới nhà mày đâu rồi? Đừng nói với tao là mày làm nó mềm lòng nữa đấy nhé?"

    hide jat binhthuong
    show jat dien at right with vpunch
    j "HA HA HA HA HA! Không quan trọng! Vì ván cờ thật sự nằm ngay dưới chân mày kia kìa!"
    j "Nhìn xuống bến cảng số 9 đi, Kubet! 'Chuyến tàu Không Số' của tao sắp nhổ neo sau 15 phút nữa!"
    j "Cả chục kẻ ngu ngốc tin vào kèo 'MrBeast tặng 1000$' và mấy tin nhắn 3 giờ sáng đang bị nhốt dưới hầm tàu đó — chuẩn bị ra thẳng đảo đấu giá ngoài khơi!"
    j "Bây giờ chọn đi, người hùng: ở lại đây đánh với tao và để con tàu rời bến... hay chạy xuống cứu đám người xa lạ đó rồi nhìn tao biến mất trong màn đêm?"
    u "(rè lên gấp gáp trong tai nghe) Hắn nói thật. Radar hàng hải vừa bắt được một con tàu tắt bộ phát định vị tại kho số 9. Câu giờ thêm 20 giây — tao cần gói tin bắt tay để chọc thủng cổng điều khiển bến cảng."

    menu:
        "giữa cơn mưa trên sân thượng, kubet chọn nước đi nào?"
        "không nói nhiều — lao thẳng tới dập jat ngay lập tức":
            $ gan += 2
            if co_gay:
                a "mày diễn kịch đủ rồi đấy jat, ăn cây gậy của bố mày đi!"
            else:
                a "chọn cái loz! tao đập mày trước rồi xuống đập luôn bến cảng của mày!"
            play sound "audio/bang.mp3"
            scene bg santhuong at earthquake
            show kubet ngau at left
            show jat dien at right
            j "Á đù! Máu liều của mày vẫn không giảm chút nào nhỉ! Thế thì xuống kho số 9 mà xem ai mới là kẻ cười cuối cùng!"
            hide jat dien with moveoutright
            a "đm nó quăng lựu đạn khói chuồn xuống cầu thang thoát hiểm rồi!"
            u "(qua tai nghe) Mục tiêu đang di chuyển về kho số 9. Tao đã khóa được cổng phụ phía tây — chạy tới điểm hẹn ngay."

        "đấu khẩu giữ chân jat để giọng lạ phá xong tường lửa bến cảng":
            $ aram += 2
            a "tao tưởng mày bày ra trò gì ghê gớm lắm, hóa ra vẫn chỉ là thằng đi lừa mấy đứa nhẹ dạ rồi nhốt xuống tàu trốn chui trốn lủi à jat?"
            j "CÁI GÌ?! MÀY DÁM COI THƯỜNG KẾ HOẠCH CẢ NĂM TRỜI CỦA TAO À?!"
            j "Mày cứ cười đi! Chưa đầy 10 phút nữa con tàu rời hải phận, lúc đó mày có khóc cũng muộn rồi!"
            hide jat dien with moveoutright
            play sound "audio/pop.mp3"
            u "(qua tai nghe) Hoàn tất. Cổng điều khiển kho số 9 đã bị chiếm quyền một phần. Tỉ lệ thành công vừa nhảy từ 19%% lên 57%%. Tới điểm tập kết ngay."
            a "đm mày làm việc gắt thật đấy... rốt cuộc mày là ai vậy?!"
            u "Tới nơi rồi sẽ thấy."

    jump ch5_climax
