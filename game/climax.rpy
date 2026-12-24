## climax.rpy — Hồi cuối: Đột nhập kho số 9 (2 bước gay cấn), cú Reveal người bạn cũ Aram & các kết cục.

label ch5_climax:
    stop music fadeout 0.5
    play music "audio/bgm_hacker.mp3" fadein 0.5 loop

    ## BƯỚC 1: Đột nhập kho số 9 theo chỉ dẫn khó hiểu của giọng bí ẩn ??? ##
    scene bg saohuyet with Dissolve(0.7)
    if co_gay or gan >= 2:
        show kubet ngau at left with moveinleft
    else:
        show bình thường at left with moveinleft

    a "đây là kho hàng số 9... đèn tím lập lòe, xung quanh toàn camera với lính gác"
    play sound "audio/pop.mp3"
    u "(qua tai nghe) Camera số 2 quay góc 110 độ mỗi 4,2 giây. Điểm mù kéo dài đúng 1,8 giây. Đừng thở to, mất tập trung."
    a "mày cứ nói như máy tính thế bố ai mà theo kịp!! rốt cuộc sao mày lại giúp tao?!"
    u "Vì mã khóa bến cảng của thằng Jat viết ẩu như bãi rác. Nhìn ngứa mắt. Với lại... nợ cũ chưa trả."
    a "nợ cũ?! khoan đã — cửa sắt trước mặt đang khóa mã số!"

    menu:
        "chọn cách đột nhập vào trung tâm kho hàng:"
        "tin tuyệt đối vào giọng lạ, căn đúng 1,8 giây điểm mù rồi nhập dãy mã nó đọc":
            $ aram += 2
            $ bao_dong = False
            u "3... 2... 1... đi. Nhập 0-4-1-9-9-X."
            play sound "audio/pop.mp3"
            "cánh cửa điện tử trượt mở không một tiếng động"
            a "vcl chuẩn tới từng mili giây..."

        "kệ mẹ đếm giây, đập thẳng hộp cầu dao gây nhiễu rồi đạp cửa xông vào!":
            $ gan += 2
            $ bao_dong = True
            play sound "audio/bang.mp3"
            scene bg saohuyet at earthquake
            show kubet ngau at left
            a "tính toán đau đầu vcl, đạp cửa cho nhanh!"
            u "(thở dài trong tai nghe) ...Biết ngay. Não mày chỉ có đúng một thuật toán: đâm thẳng. Báo động tầng 1 vừa bật rồi đấy."

    ## CÚ REVEAL: Màn hình phòng điều khiển bật sáng — lộ diện Aram, người bạn cũ lâu năm không gặp! ##
    scene bg hacker with Dissolve(0.6)
    show aram bongan at center
    u "Mày vào được hành lang lõi rồi. Khóa cơ học phòng điều khiển tàu nằm ngay sau cánh cửa trước mặt."
    a "đợi đã! cái màn hình tường bên cạnh... là phòng máy của mày đúng không?!"
    a "bật đèn lên đi! mày giúp tao cả đêm nay rồi, ít nhất cũng cho tao biết mặt mày chứ!"
    u "...Phiền phức thật. Xác suất mày quên mặt tao là 37%%. Nhưng thôi, cũng mấy năm rồi."

    play sound "audio/pop.mp3"
    hide aram bongan
    show aram hienmat at center with Dissolve(0.8)
    a "ĐM... KHOAN ĐÃ..."
    a "ARAM?! MÀY LÀ THẰNG ARAM HỒI XƯA ĐÓ HẢ?! MÀY BIẾN ĐI ĐÂU MẤY NĂM NAY VẬY?!"
    r "Tao không biến mất. Tao chỉ tắt trạng thái hiển thị thôi."
    r "Lâu không gặp, Kubet. Trông mày vẫn ồn ào y như hồi cấp ba."
    a "vcl bạn cũ biến mất 3 năm, gặp lại thì thành hacker ẩn dật gánh tao giữa đêm 3 giờ sáng!!"
    r "Chuyện cũ để sau. Jat vừa khóa trái buồng giam nạn nhân dưới cảng và kích hoạt lệnh nhổ neo từ xa."
    if not bao_dong and aram >= 2:
        r "Nhờ mày không làm nổ báo động, tao đã chui sâu được vào lớp mã hóa thứ 2. Mày chỉ cần cầm chân hắn đúng 30 giây thôi."
    else:
        r "Hệ thống đang báo động nên tường lửa tự đổi khóa liên tục. Mày phải tự cầm chân hắn lâu hơn một chút để tao bẻ tay từng lớp."
    r "Sẵn sàng chưa, người bạn cũ?"
    a "tới luôn đi aram! đêm nay cho thằng jat hết đường chạy!"

    ## BƯỚC 2: Cao trào trong sào huyệt Jat — Đếm ngược 30 giây ##
    scene bg saohuyet with Dissolve(0.7)
    play music "audio/bgm_boss.mp3" fadein 0.5 loop

    if co_gay or gan >= 2:
        show kubet ngau at left with moveinleft
    else:
        show bình thường at left with moveinleft

    show jat binhthuong at right with moveinright
    j "Ngạc nhiên thật đấy. Qua được cả cửa lõi mà vẫn còn lành lặn cơ à?"
    a "Dừng con tàu lại đi, Jat! Trò bắt cóc nhốt người ngoài cảng của mày chấm dứt ở đây rồi!"

    hide jat binhthuong
    show jat dien at right with vpunch
    j "CHẤM DỨT?! HA HA HA! Đồng hồ đếm ngược còn đúng 30 giây nữa là tàu rời khỏi bến!"
    j "Một khi ra khỏi hải phận, không ai tìm thấy dấu vết của tao đâu — còn mày sẽ nằm lại cái kho hàng này vĩnh viễn!"
    j "KHỈ GAY! XỬ NÓ NGAY CHO TAO!!"

    show khigay satthu at center with moveinright
    k "..."
    j "Mày đứng đực ra đó làm gì?! Đâm nó đi!"

    hide khigay satthu
    play sound "audio/sfx_heartbeat.wav"
    show khigay yandere at center with vpunch
    k "Xin lỗi đại ca Jat... nhưng lưỡi dao này không bao giờ chĩa vào tim Kubet được."
    k "Tao yêu anh ấy. Thật lòng, duy nhất, và không có bất kỳ hợp đồng nào mua nổi điều đó."
    j "CÁI DELL GÌ?! MÀY PHẢN TAO CHỈ VÌ THẰNG KUBET NÀY À?! ĐÚNG LÀ ĐỒ ĐIÊN!!"

    if tuyen_dao or harem_mode:
        show girl2 at right with moveinright
        d "ĐỨNG LẠI! Anh Kubet là của tôi, không ai được đụng vào anh ấy!"
        k "Cút ra! Người đứng chắn trước mặt anh ấy ngay lúc này là TAO!"
        d "Tôi sắp sinh con cho anh ấy rồi!"
        j "KHOAN ĐÃ... Cái kho hàng của tao đang biến thành cái chợ tình cảm gì thế này?! Tụi mày có coi trùm cuối ra gì không hả?!"
        a "ĐM CẢ LŨ IM HẾT ĐI!! CÒN 15 GIÂY NỮA TÀU CHẠY KIA KÌA!!"
        hide girl2

    play sound "audio/pop.mp3"
    r "(qua tai nghe, giọng gấp gáp hiếm thấy) Kubet! 92%%... 96%%... Tường lửa cuối cùng cần ngắt cầu nối vật lý ngay sau lưng Jat — hoặc mày phải tự dứt điểm ngay bây giờ! 5 giây nữa!"

    menu:
        "5 giây định mệnh — kubet làm gì?"
        "lao qua mặt jat giật phăng cầu nối cho aram khóa động cơ tàu & báo cảnh sát biển!" if aram >= 1 or gan >= 2:
            jump ending_heist_true

        "hô lên: 'khỉ gay với ngọc linh hợp sức chặn jat, xong việc anh lo cả hai!'" if harem_mode or (khi_gay >= 2 and tinh_cam >= 1):
            jump ending_harem_god

        "quay sang nắm tay khỉ gay: 'bỏ jat đi, anh chọn em!'" if khi_gay >= 2:
            jump ending_yandere

        "nắm tay ngọc linh phá cửa thoát khỏi kho hàng trước khi mọi thứ nổ tung" if tuyen_dao and tinh_cam >= 1:
            jump ending_ngoclinh

        "mặc kệ đếm ngược — lao thẳng vào tay đôi sống mái với jat!":
            jump ending_batman_joker


label ending_heist_true:
    a "ARAM! 3... 2... 1... ĐẾN LƯỢT MÀY ĐẤY!!"
    play sound "audio/bang.mp3"
    scene bg saohuyet at earthquake
    show kubet ngau at left
    show jat dien at right
    "kubet lao vút qua cú vung gậy của jat, giật phăng hộp dây cáp đỏ rực sau bảng điều khiển!"
    play audio "audio/ship.mp3"
    r "(qua tai nghe) 100%%. Đã cắt động cơ tàu, mở toàn bộ khóa buồng giam và gửi thẳng tọa độ bến cảng số 9 cho cảnh sát biển."
    j "KHÔNGGG!! CON TÀU DỪNG RỒI... TIẾNG CÒI CẢNH SÁT ĐANG TỚI!!"
    "ánh đèn xanh đỏ quét rực qua ô cửa sổ kho hàng, tiếng còi hụ vang dội cả bến cảng"
    j "(lùi sát mép cầu cảng, vẫn nở nụ cười lạnh gáy) Khá lắm, Kubet... cả thằng bạn chuột chũi đứng sau lưng mày nữa."
    j "Nhưng trò chơi giữa tao với mày không kết thúc dễ thế đâu..."
    play sound "audio/bang.mp3"
    hide jat dien with moveoutright
    "jat gieo mình thẳng xuống làn nước đen ngòm ngoài bến cảng rồi biến mất không dấu vết"
    a "đm nó nhảy biển trốn mất rồi... nhưng ít ra cứu được hết người trên tàu!"

    scene bg hacker with Dissolve(1.0)
    play sound "audio/sfx_victory.wav"
    play music "audio/bgm_hacker.mp3" fadein 0.5 loop
    show kubet ngau at left
    show aram hienmat at right
    a "này aram... cảm ơn mày nhé. Mấy năm không gặp mà mày vẫn cứu mạng tao"
    r "Đừng cảm động sớm. Xác suất Jat quay lại trả thù trong 6 tháng tới là 88,2%%."
    r "Lần sau đừng có bấm vào tin nhắn 3 giờ sáng nữa. Tắt kết nối đây."
    hide aram hienmat with Dissolve(0.6)
    a "ơ đm thằng này vẫn khó hiểu y như hồi xưa... nhưng đỉnh thật!"
    $ unlock_ending("heist_true")
    "— Hết —"
    return


label ending_yandere:
    play music "audio/bgm_yandere.mp3" fadein 0.4 loop
    a "Khỉ Gay, bỏ thằng Jat đi! Tao chọn mày!"
    k "...Kubet? Mày nói thật... mày thật sự chọn tao sao?!"
    play sound "audio/bang.mp3"
    hide jat dien with moveoutright
    k "(vung một cú đá trời giáng hất văng Jat qua đống thùng hàng)"
    k "Tốt lắm... từ giây phút này, không còn Jat, không còn con tàu nào, không còn bất kỳ ai chen vào giữa hai đứa mình nữa."
    show sợ at left with vpunch
    hide kubet ngau
    hide bình thường
    a "khoan đã... mày cứu tao xong rồi sao lại lôi sợi dây thừng với ổ khóa số ra vậy khỉ gay?!"
    k "Vì tao yêu mày quá nhiều, Kubet à~ Nếu để mày đi lung tung, lỡ mày lại nhìn con nào khác thì sao?"
    k "Đừng sợ... tao nấu sẵn bún đậu không hành ở dưới tầng hầm rồi. Từ nay chỉ có hai đứa mình thôi."
    r "(rè lên trong tai nghe) Kubet? Tín hiệu định vị của mày đang đi xuống 2 tầng dưới mặt đất... KUBET?!"
    $ unlock_ending("yandere")
    "— Hết —"
    return


label ending_ngoclinh:
    a "Ngọc Linh! Chạy theo anh!"
    d "Dạ chồng yêu!"
    play sound "audio/bang.mp3"
    scene biển with Dissolve(1.2)
    play music "audio/bgm_chill.mp3" fadein 0.5 loop
    show bình thường at left
    show girl2 at right
    d "cuối cùng cũng thoát khỏi thằng Jat với ông Khỉ Gay đáng sợ đó rồi"
    a "haiz... đm ban đầu chỉ muốn có con ghệ lúc 3 giờ sáng, ai ngờ được hẳn vợ kèm một rổ biến cố"
    d "anh chịu trách nhiệm với em thật chứ?"
    a "ừ thì... trong cái rủi có cái may vậy"
    r "(qua tai nghe) Xác suất mày hạnh phúc: chưa đủ dữ liệu. Chúc may mắn, bạn cũ."
    $ unlock_ending("ngoclinh")
    "— Hết —"
    return


label ending_harem_god:
    a "KHỈ GAY! NGỌC LINH! HỢP SỨC CHẶN THẰNG JAT LẠI, XONG VIỆC ANH LO CẢ HAI!!"
    k "VÌ KUBET — TỚI LUÔN!!"
    d "TIẾN LÊN!!"
    play sound "audio/bang.mp3"
    play audio "audio/ek.mp3"
    scene bg saohuyet at earthquake
    show kubet ngau at left
    show jat dien at right
    j "KHOAN ĐÃ SAO CẢ HAI ĐỨA BAY ĐÁNH TAO?! TAO LÀ TRÙM CUỐI MÀ!!"
    hide jat dien with moveoutright

    scene phòng ngủ with Dissolve(1.0)
    play sound "audio/sfx_victory.wav"
    play music "audio/bgm_comedy.mp3" fadein 0.5 loop
    show bình thường at center
    show khigay yandere at left
    show girl2 at right
    k "thống nhất rồi nhé: thứ 2-4-6 Kubet thuộc về tao, cấm liếc ngang liếc dọc!"
    d "thứ 3-5-7 anh ấy phải ở nhà chăm em, chủ nhật hai đứa chia đôi!"
    a "đm từ thằng ế 3 giờ sáng giờ không có nổi một ngày nghỉ phép... mà thôi đẹp trai nó khổ thế đấy"
    r "(qua màn hình) Tình huống nằm ngoài mọi mô hình xác suất tao từng học. Chịu thua mày luôn, Kubet."
    $ unlock_ending("harem_god")
    "— Hết —"
    return


label ending_batman_joker:
    a "KỆ MẸ ĐẾM NGƯỢC! ĐÊM NAY TAO VỚI MÀY GIẢI QUYẾT DỨT ĐIỂM LUÔN ĐI JAT!!"
    j "HAHAHA ĐÚNG THỨ TAO CHỜ ĐỢI ĐẤY KUBET!! LÊN ĐI!!"
    play sound "audio/bang.mp3"
    play audio "audio/ek.mp3"
    scene bg saohuyet at earthquake
    show kubet ngau at left
    show jat dien at right
    "cả hai lao vào đánh nhau tưng bừng giữa kho hàng... đúng lúc đó khỉ gay với ngọc linh cũng nhào vào kéo áo kubet!"
    j "Hahaa lo giữ cái mạng mày khỏi hai người thương kia đi đã, Kubet! Hẹn gặp lại ở ván sau!"
    hide jat dien with moveoutright

    scene bg santhuong with Dissolve(1.0)
    play music "audio/bgm_comedy.mp3" fadein 0.4 loop
    show sợ at left
    show khigay yandere at right
    k "CHẠY ĐI ĐÂU KUBET ƠI?! TAO YÊU MÀY MÀ!!"
    d "(chạy phía sau) ĐỨNG LẠI NÓI CHUYỆN CHO RÕ ĐÃ CHỒNG ƠI!!"
    a "ĐM CỨU TAO ARAM ƠI!! SAO ĐỜI TAO KHỔ THẾ NÀY!!"
    r "(nhìn màn hình camera) Xác suất mày chạy thoát khỏi hai người đó: 0,4%%. Tự lo đi bạn cũ."
    $ unlock_ending("batman_joker")
    "— Hết —"
    return
