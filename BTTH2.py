# (1): phân tích và thiết kế giải pháp
# Input: người dùng nhập lựa chọn menu (kiểu str), nhập tên bài hát (str), nhập vị trí (str hoặc số)
# Output: in ra danh sách phát, thông báo thêm/xóa, sắp xếp, hoặc thoát chương trình
#
# Giải pháp:
# - Dùng vòng lặp while True để hiển thị menu chính cho đến khi chọn thoát
# - Dùng list để lưu danh sách bài hát
# - Chức năng 1: thêm bài hát
#   + Có menu con với 2 lựa chọn: thêm vào cuối hoặc chèn vào vị trí cụ thể
#   + Nếu thêm vào cuối thì dùng append()
#   + Nếu chèn vào vị trí thì dùng insert(index, value)
# - Chức năng 2: xem danh sách phát
#   + Duyệt list bằng enumerate() để in ra số thứ tự và tên bài hát
# - Chức năng 3: xóa bài hát
#   + Có menu con với 2 lựa chọn: xóa theo tên hoặc xóa theo số thứ tự
#   + Nếu xóa theo tên thì dùng remove(), cần kiểm tra tồn tại
#   + Nếu xóa theo số thứ tự thì dùng pop(index), cần kiểm tra index hợp lệ
# - Chức năng 4: sắp xếp và trích xuất
#   + Có menu con với 2 lựa chọn: sắp xếp A-Z hoặc hiển thị 3 bài hát đầu tiên
#   + Nếu sắp xếp thì dùng sort()
#   + Nếu hiển thị thì lấy list[0:3]
# - Chức năng 5: thoát chương trình
#   + In thông báo và break vòng lặp
# - Edge case:
#   + Nếu nhập lựa chọn ngoài phạm vi thì báo "Lựa chọn không hợp lệ"
#   + Nếu nhập tên bài hát thừa khoảng trắng thì dùng strip()
#   + Nếu nhập sai vị trí (ngoài phạm vi hoặc không phải số) thì báo lỗi
#
# Pseudocode:
# while True:
#   in menu chính
#   nhập lựa chọn
#   match choice:
#       case "1": vào menu con thêm bài hát
#       case "2": hiển thị danh sách phát
#       case "3": vào menu con xóa bài hát
#       case "4": vào menu con sắp xếp/trích xuất
#       case "5": thoát
#       case _: báo lỗi



list_music = ["come my way", 'đừng làm trái tim anh đau', "golden hour", "Ghost avenue"]

while True:
    print('====== MENU QUẢN LÝ DANH SÁCH PHÁT ======\n' \
    '1. Thêm bài hát vào danh sách phát\n' \
    '2. Xem danh sách phát\n' \
    '3. Xóa bài hát khỏi danh sách\n' \
    '4. Sắp xếp và trích xuất danh sách\n' \
    '5. Thoát chương trình')
    print('='*41)
    choice = input('Nhập lựa chọn của bạn: ')

    match choice:
        case '1':
            print()
            print('--- Thêm bài hát ---')
            choice_sub = input("1. Thêm bài hát vào cuối danh sách\n" \
            "2. Chèn vào vị trí cụ thể\n" \
            "Nhập lựa chọn: ")
            match choice_sub:
                case '1':
                    new_music = input('Nhập tên bài hát: ').strip()
                    list_music.append(new_music)
                case '2':
                    new_music = input('Nhập tên bài hát: ').strip()
                    index = int(input("Nhập vào vị trí mà bạn muốn thêm: ").strip())
                    list_music.insert(index, new_music)
                    print(list_music)
                case _:
                    print('lựa chọn không hợp lệ')
            print()
        case '2':
            print()
            print("--- Danh sách phát ---")
            for index, music in enumerate(list_music, 1):
                print(f"{index}. {music}")
            print()
        case '3':
            print()
            print("--- Xóa bài hát ---")
            choice_sub = input("1. Xóa theo tên bài hát\n" \
            "2. Xóa theo số thứ tự\n" \
            "Nhập lựa chọn: ")
            match choice_sub:
                case '1':
                    name_music = input("Nhập tên bài hát bạn muốn xóa: ").strip().lower()
                    print("Xóa theo tên")
                    found = False
                    for index, music in enumerate(list_music):
                        if (music == name_music):
                            found = True
                            print("Đã tìm thấy bài hát")
                            list_music.remove(name_music)
                            print('Đã xóa thành công!')
                    if found == False:
                        print('Tên bạn muốn xóa không tồn tại!!')
                case '2':
                    index_music = int(input("nhập số thứ tự mà bạn muốn xóa: ").strip())
                    if index_music >= len(list_music):
                        print("Vị trí bạn muốn xóa không tồn tại")
                        continue
                    print('Xóa theo vị trí')
                    value_remove = list_music.pop(index_music)
                    print(f"bạn đã xóa giá trị tại vị trí {index_music} giá trị là: {value_remove}")

                case _:
                    print("Lựa chọn không hợp lệ!!")
        case '4':
            print()
            print("--- Sắp xếp và trích xuất danh sách ---")
            choice_sub = input("1. Sắp xếp danh sách phát theo bảng chữ cái A-Z\n" \
            "2. Hiển thị 3 bài hát đầu tiên\n" \
            "Nhập lựa chọn: ")
            match choice_sub:
                case '1':
                    print("sắp xếp a-z")
                    list_music.sort()
                    list_music.sort()
                    print('Đã sắp xếp xong')
                case '2':
                    print("hiển thị 3 bài hát đầu tiên")
                    print(list_music[0:3])
                case _:
                    print()
        case '5':
            print()
            print('Thoát chương trình!')
            break
        case _:
            print('Giá trị nhập không tồn tại!')