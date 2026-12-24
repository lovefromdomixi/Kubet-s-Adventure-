## route_dao.rpy — Tuyến 2: Ngõ vắng -> Bắt cóc lên Chuyến tàu Không Số -> Đảo Ngọc Linh -> Đối đầu Khỉ Gay & hội tụ kho số 9.

label tinhhuong4:
    $ tuyen_dao = True
    stop music fadeout 0.5
    play music "audio/nhạc2.mp3" fadein 0.4 loop
    scene ngõ
    hide text3
    show sợ at left with moveinleft
    a "có đúng địa chỉ không đấy"
    a "sao lại hẹn nhau ở chỗ dell nào đây"
    show d2 at right with moveinright
    b "không có em gái nào mày đâu"
    a "ek ek"
    b "mày sẽ đi theo tao"
    hide d2
    show d1 at right
    a "vcl từ từ anh giai"
    a "thời buổi này ai còn đi bắt cóc"

    play sound "audio/pop.mp3"
    u "(tiếng lạ rè lên từ điện thoại trong túi) Cảnh báo: 3 tín hiệu lạ đang áp sát. Bẫy của Jat — chạy ngay..."
    a "hả?! thằng nào vừa nói trong điện thoại tao thế?! tên Jat?!"
    b "đại ca Jat bảo tao cắt sạch liên lạc của mày rồi, khỏi gọi cứu viện!"

    menu:
        "kubet làm gì đây?"
        "giả vờ bình tĩnh, tính bài chuồn":
            $ gan += 1
            a "bình tĩnh nào anh giai, ta nói chuyện văn minh"

        "xin tha":
            $ gan -= 1
            a "anh ơi tha em, em còn mẹ già"
            b "mẹ mày để đó tao lo"
            a "đm xin cũng không được, đành dùng mẹo vậy"

    if co_gay:
        hide sợ
        show kubet ngau at left
        a "à quên tao có mang gậy, nhưng trước khi đánh để anh cho chú một mẹo này"
        $ gan += 1
    else:
        a "để anh cho chú một mẹo này"

    b "mẹo gì"
    hide sợ
    hide kubet ngau
    show vui at left
    a "mẹo mày bé"

    "....."

    show h
    hide vui
    hide d1
    play sound "audio/bang.mp3"
    play audio "audio/ek.mp3"
    "bang"
    stop music fadeout 0.5

    pause 0.5
    jump ch2_tu


label ch2_tu:
    play music "audio/tù2.mp3" fadein 0.4 loop
    scene tù
    show bình thường at left
    a "chóng mặt vc"
    hide bình thường
    show sợ at left
    a "đây là đâu"
    "helo"
    a "đm ai đấy"
    show girl at right with moveinright
    c "đừng sợ"
    a "baby girl"
    c "hả"
    a "không có gì"
    c "haiz anh có nhớ mình bị đưa lên đây thế nào không"
    a "....."
    hide sợ
    show cay at left
    a "đúng rồi đm thg chó đấy lừa bố mày"
    c "gia đình tôi rất cần tiền"
    c "tự nhiên có một kẻ trên mạng nói sẽ cho tôi 1000$"
    c "nếu tôi đến được địa điểm mà hắn nói"
    c "tôi tưởng đó là mrBeast"
    c "khi đến nơi trước cả khi tôi nhận ra thì đã bị đưa đến đây rồi"
    a "ngu dell chịu được"
    c "hả"
    a "không có gì"
    hide cay
    show vui at left
    a "được ở chung với một em gái mlem"
    a "đúng là trong cái rủi có cái may"
    c "cũng có rất nhiều người bị nhốt ở khoang bên cạnh... nghe bọn gác tàu bảo tụi mình sắp bị đưa ra đảo đấu giá cho đại ca tên 'Jat'..."
    a "lại là thằng Jat chó chết! Đm nó bắt cóc người cả tàu luôn à?!"

    play sound "audio/pop.mp3"
    u "(loa nhỏ trong góc hầm rè lên) ...Tín hiệu âm thanh ổn định. Chào buổi đêm, Kubet. Có vẻ xác suất mày tự chui đầu vào rọ vẫn luôn là 100%%."
    c "ơ... giọng ai phát ra từ cái loa vậy?!"
    a "ĐM LẠI LÀ MÀY À?! MÀY LÀ THẰNG DELL NÀO MÀ HACK ĐƯỢC CẢ LOA TÀU THẾ?!"
    u "Đừng lãng phí băng thông cho câu hỏi thừa. Tao vừa chiếm quyền điều khiển chân vịt con tàu này. Chuẩn bị va chạm sau 10 giây."

    menu:
        "kubet trả lời sao?"
        "trấn an cô gái: 'em bám chặt vào, hình như có ai đó đang phá con tàu này để cứu mình'":
            $ tinh_cam += 1
            $ gan += 1
            $ aram += 1
            a "em bám chặt vào đây, kệ thằng thần kinh trên loa là ai, có vẻ nó đang tìm cách cho tụi mình thoát!"
            c "...cảm ơn anh, có anh ở đây em đỡ sợ hẳn"
            u "(qua loa) Ghi nhận. Bắt đầu ghi đè tọa độ lái."

        "quát vào cái loa: 'ê thằng lạ mặt, mày làm kiểu gì thì làm đừng để tao chết chìm!'":
            $ tinh_cam -= 1
            $ aram += 1
            a "em tự lo đi, ê cái loa! mày hack kiểu gì nhớ chừa đường sống cho tao nhé!"
            c "...anh nói thế mà nghe được à"
            u "(qua loa) Xác suất sống sót sau cú đâm: 62,8%%. Con số đẹp rồi đấy."

    a "tối quá dell nhìn thấy mặt em nó"
    a "này này là em gì ơi"
    stop music fadeout 0.5
    jump ch3_tau


label ch3_tau:
    scene tù at earthquake
    show sợ at left
    show girl at right
    play audio "audio/ship.mp3"
    c "cái gì vậy?"
    b "đm đâm mé tàu vào đá ngầm rồi"
    b "bố mày chuồn trước đây"
    u "(qua loa) Lệch góc lái 14 độ so với tính toán. Gọi là... sai số chấp nhận được. Nhảy khỏi tàu đi, Kubet."
    a "SAI SỐ CÁI LOZ!! MÀY TÍNH CHO TAO HẸO LUÔN À?!"
    a "cho tao theo với đm!!"

    menu:
        "tàu sắp chìm! kubet làm gì?"
        "quay lại cứu cô gái":
            $ cuu_co = True
            $ tinh_cam += 2
            $ gan += 1
        "chạy theo kẻ bí ẩn để thoát thân":
            $ cuu_co = False
            $ tinh_cam -= 1

    scene h at earthquake
    play audio "audio/ship.mp3"
    c "ahhhhhhhh"
    if cuu_co:
        a "anh sẽ cứu em baby"
    else:
        a "xin lỗi em, anh còn phải sống để làm người"
    $ renpy.pause(3.0)
    jump ch4_dao


label ch4_dao:
    scene biển with Dissolve(3.0)
    show ngủ with Dissolve(3.0)
    play music "audio/bgm_chill.mp3" fadein 0.6 loop
    a "zzzzzz"
    a "zzzzzzzzz"
    a "zzzzzzzzzzzzz"
    hide ngủ
    show bình thường with vpunch
    a "đm mình vẫn chưa hẹo"
    show girl2 at right with moveinright
    c "ANH YÊU TỈNH RỒI À!!"
    if not cuu_co:
        c "anh bỏ em mà em vẫn cứu anh đó nha"
    hide bình thường
    show sợ at left with move
    hide sợ
    show sợ at left with vpunch
    a "đm cái loz thế"
    a "cô là ai"
    c "em nè baby của anh đây"
    c "cái dell gì"
    c "à quên em chưa giới thiệu mình"
    c "em là ngọc linh vợ tương lai của anh nè"
    a "vợ cái dell gì tao quen dell gì mày!!"
    d "quá đáng lắm đó"
    d "anh là người đầu tiên đối xử tốt với em như vậy"
    d "em còn để anh ra bên trong còn gì"
    a "cái dell gì mày đừng có xàm loz"
    d "em chỉ nói sự thật thôi"
    d "anh định bỏ đứa con trong bụng ư"
    show cay at left with vpunch
    a "đm sao số tôi khổ thế này"

    ## Màn Khỉ Gay Yandere khẳng định tình yêu & đụng độ Ngọc Linh ##
    stop music fadeout 0.4
    play sound "audio/bang.mp3"
    play music "audio/bgm_yandere.mp3" fadein 0.4 loop
    show khigay satthu at center with moveinright
    k "AI CHO MÀY CHẠM VÀO KUBET HẢ CON KIA?!"
    a "ĐM LẠI AI NỮA ĐÂY?! KHỈ GAY?!"
    d "ơ ông này là ai vậy chồng? bạn của anh à?"
    hide khigay satthu
    play sound "audio/sfx_heartbeat.wav"
    show khigay yandere at center with vpunch
    k "Bạn á? Đừng có xúc phạm tình cảm của tao!"
    k "Jat thuê tao đi dọn sạch đám sống sót sau vụ đắm tàu... nhưng tao tới đây chỉ vì một lý do duy nhất: TAO YÊU KUBET."
    k "Tao theo dõi anh ấy cả năm trời, giữ từng tấm ảnh, thuộc từng thói quen — tao không phải kẻ đứng sau ai, càng không nhường anh ấy cho mày!"
    d "cái gì?! tôi mới là vợ tương lai, anh ấy còn nắm tay tôi lúc tàu chìm!"
    k "xì! mày biết Kubet thích ăn bún đậu mắm tôm không hành, đi dép cỡ 42, ngủ hay chảy dãi không?! TAO BIẾT HẾT ĐẤY!!"
    a "ĐM SAO MÀY BIẾT TAO NGỦ CHẢY DÃI HẢ THẰNG BIẾN THÁI?!"
    k "vì đêm nào tao cũng đứng ngoài cửa sổ nhìn mày ngủ đó Kubet yêu dấu~"
    play music "audio/bgm_comedy.mp3" fadein 0.4 loop
    d "ghê tởm quá! chồng ơi đuổi ông này đi!"
    k "mày mới là đứa cút đi! nếu không tao xiên mày rồi đưa Kubet về nơi chỉ có hai đứa tao!!"

    play sound "audio/pop.mp3"
    u "(bộ đàm dạt vào bờ tự bật sóng) Tín hiệu sinh tồn xác nhận. Bọn mày trôi dạt ngay sát kho hàng số 9 — trung tâm điều hành chuyến tàu của Jat."
    u "Đám người còn lại từ con tàu vẫn đang bị nhốt trong kho. Muốn chấm dứt trò chơi của Jat thì đi thẳng về phía ánh đèn tím cách đó 500 mét."

    menu:
        "kubet xử lý tình huống này thế nào?"
        "quát lại: 'trẻ con mới chọn, anh chọn cả hai! giờ đi đánh jat đã!'":
            $ harem_mode = True
            $ gan += 1
            $ khi_gay += 2
            $ tinh_cam += 1
            hide cay
            show kubet ngau at left
            a "im hết! trẻ con mới chọn, đàn ông đẹp trai chọn cả hai! giờ kéo nhau đi đập thằng jat trước!"
            k "...Anh nói thật không Kubet? Nếu anh không bỏ rơi tao... tao tạm tha cho con này hôm nay."
            d "hừ, nể mặt anh em tạm đình chiến với ông biến thái này một hôm!"
            jump ch5_climax

        "vỗ vai khỉ gay nhờ nó cầm dao đi đầu mở đường":
            $ khi_gay += 2
            $ gan += 1
            a "khỉ gay, nếu mày thật lòng muốn bảo vệ tao thì cầm dao đi đầu mở đường tới kho số 9 đi"
            k "Mày tin tưởng tao... Kubet, bất kỳ thằng nào cản đường mày đêm nay đều phải trả giá!"
            d "ơ còn em?! em cũng đi theo trông chừng anh!"
            jump ch5_climax

        "thôi mệt quá, ở lại bờ biển chấp nhận trách nhiệm với ngọc linh luôn" if tinh_cam >= 1:
            jump ending_ngoclinh_som

        "giả vờ đi vệ sinh rồi chuồn một mình":
            jump ending_run

label ending_ngoclinh_som:
    hide khigay yandere with moveoutright
    d "em biết anh sẽ không bỏ em mà"
    a "ừ thì... trong cái rủi có cái may, kệ mẹ thằng jat với thằng khỉ gay"
    $ unlock_ending("ngoclinh")
    "— Hết —"
    return

label ending_run:
    hide khigay yandere
    hide girl2
    a "anh đi vệ sinh cái nhé mấy đứa..."
    if gan >= 2:
        a "ít ra đoạn đầu mình cũng ngầu, còn giờ chạy là thượng sách"
    $ unlock_ending("chay_tron")
    "— Hết —"
    return
