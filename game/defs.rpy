## defs.rpy — Nhân vật, hình ảnh mới (chuẩn PC 1080p & Android), biến trạng thái,
## hệ thống mở khóa Ending và màn hình Splashscreen Intro game.

## 1. Nhân vật #################################################################
define a = Character("kubet", color="#4fc3f7")
define b = Character("kẻ bí ẩn", color="#e57373")
define c = Character("cô gái bí ẩn", color="#f48fb1")
define d = Character("ngọc linh", color="#ce93d8")
define j = Character("jat", color="#ab47bc")
define k = Character("khỉ gay", color="#ff4081")
define u = Character("???", color="#69f0ae")
define r = Character("aram", color="#69f0ae")

## 2. Hình ảnh mới (scale mượt lên 1920x1080 mà vẫn nhẹ RAM/APK) ###############
image jat binhthuong = Transform("images/jat_binhthuong.png", zoom=1.15)
image jat dien = Transform("images/jat_dien.png", zoom=1.15)
image khigay satthu = Transform("images/khigay_satthu.png", zoom=1.15)
image khigay yandere = Transform("images/khigay_yandere.png", zoom=1.15)
image aram bongan = Transform("images/aram_bongan.png", zoom=1.15)
image aram hienmat = Transform("images/aram_hienmat.png", zoom=1.15)
image kubet ngau = Transform("images/kubet_ngau.png", zoom=1.15)

image black = Solid("#000000")
image bg intro = Transform("images/bg_intro.jpg", xysize=(1920, 1080))
image bg kubet ngu = Transform("images/bg_kubet_ngu.jpg", xysize=(1920, 1080))
image bg hacker = Transform("images/bg_hacker.jpg", xysize=(1920, 1080))
image bg santhuong = Transform("images/bg_santhuong.jpg", xysize=(1920, 1080))
image bg saohuyet = Transform("images/bg_saohuyet.jpg", xysize=(1920, 1080))

## 3. Hiệu ứng #################################################################
transform earthquake:
    xpos 0.0
    linear 0.05 xpos -10
    linear 0.05 xpos 10
    linear 0.05 xpos -8
    linear 0.05 xpos 8
    linear 0.05 xpos -5
    linear 0.05 xpos 5
    linear 0.05 xpos 0

transform fadein:
    alpha 0.0
    linear 1.0 alpha 1.0

## 4. Biến trạng thái (chỉ số nhánh truyện) ####################################
default gan = 0            # độ gan dạ / bản lĩnh của kubet
default tinh_cam = 0       # thiện cảm Ngọc Linh
default khi_gay = 0        # độ ám ảnh / tin tưởng của Khỉ Gay
default aram = 0           # độ phối hợp với tín hiệu bí ẩn (Aram)
default cuu_co = False     # có quay lại cứu cô gái trên tàu không
default co_gay = False     # có mang theo cây gậy đánh nhau không
default tuyen_dao = False  # có đi qua tuyến Con tàu -> Đảo Ngọc Linh không
default harem_mode = False # đã kích hoạt nhánh 'chọn cả hai'
default bao_dong = False   # có làm kích hoạt báo động lúc đột nhập kho số 9 không

## 5. Hệ thống theo dõi Kết Thúc (lưu vĩnh viễn cho Bộ Sưu Tập Kết Thúc) #######
default persistent.endings = set()

init python:
    ALL_ENDINGS = [
        ("secret_e", "Ế bền vững",
         "Tắt nguồn trùm chăn đi ngủ, mặc kệ cả thế giới ngoài kia."),
        ("heist_true", "Bến Cảng Đen sụp đổ",
         "Phối hợp cùng người bạn cũ Aram phá sập chuyến tàu không số của Jat."),
        ("yandere", "Hầm tình yêu",
         "Khỉ Gay lật kèo chống lại Jat và giữ Kubet lại làm của riêng mãi mãi."),
        ("ngoclinh", "Gia đình nhỏ bất đắc dĩ",
         "Nắm tay Ngọc Linh rời khỏi mọi rắc rối, nhận trách nhiệm làm bố trẻ."),
        ("harem_god", "Lịch chia ca 2-4-6",
         "Khỉ Gay và Ngọc Linh tạm đình chiến, chia lịch quản lý Kubet cả tuần."),
        ("batman_joker", "Kẻ thù định mệnh",
         "Đánh tay đôi với Jat giữa hỗn loạn, để hắn thoát đi cùng lời hẹn tái ngộ."),
        ("chay_tron", "Chuồn là thượng sách",
         "Giả vờ đi vệ sinh rồi biến mất trước khi mọi chuyện bùng nổ."),
    ]

    def unlock_ending(ending_id):
        if persistent.endings is None:
            persistent.endings = set()
        if ending_id not in persistent.endings:
            persistent.endings.add(ending_id)
            renpy.save_persistent()
            renpy.notify("Đã ghi nhận một kết thúc mới.")

## 6. Màn hình Intro giới thiệu game trước khi vào Main Menu ###################
label splashscreen:
    scene black
    with Pause(0.3)
    play sound "audio/sfx_intro.wav"
    show bg intro with Dissolve(0.8)
    $ renpy.pause(2.8, hard=False)
    scene black with Dissolve(0.6)
    return
