while True:
    print("\n+===================================================+")
    print("|          HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK         |")
    print("+===================================================+")
    print("|  1. Nhập và phân tích thông tin video             |")
    print("|  2. Chuẩn hóa tên tài khoản                       |")
    print("|  3. Kiểm tra tính hợp lệ của hashtag              |")
    print("|  4. Tìm kiếm và thay thế từ khóa trong mô tả      |")
    print("|  5. Thoát chương trình                            |")
    print("+===================================================+")
    
    user_choice = input("Mời bạn chọn chức năng (1-5): ").strip()

    if user_choice.isdigit() == False:
        print("Lựa chọn không hợp lệ! Vui lòng nhập lại.")
        continue
        
    choice = int(user_choice)
    
    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ! Vui lòng nhập lại.")
        continue

    if choice == 1:
        print("\n--- CHỨC NĂNG 1: NHẬP VÀ PHÂN TÍCH THÔNG TIN VIDEO ---")

        while True:
            username = input("Nhập tên tài khoản người đăng: ")
            if username.strip() == "":
                print("Tên tài khoản không được rỗng")
            else:
                break
                
        video_title = input("Nhập tiêu đề video: ")
        
        while True:
            video_desc = input("Nhập mô tả video: ")
            if video_desc.strip() == "":
                print("Mô tả video không được rỗng")
            else:
                break
                
        hashtag_string = input("Nhập danh sách hashtag (cách nhau bởi dấu phẩy): ")
        
        print("\n=== BÁO CÁO THỐNG KÊ ===")
        print("Tên tài khoản (clean):", username.strip())
        print("Tiêu đề video (chuẩn hóa):", video_title.strip().title())
        print("Mô tả video (clean):", video_desc.strip())
        print("Độ dài mô tả video:", len(video_desc.strip()))
        
        total_word = len(video_desc.strip().split())
        print("Số lượng từ trong mô tả:", total_word)
        
        if hashtag_string.strip() == "":
            total_hashtag = 0
        else:
            total_hashtag = hashtag_string.count(",") + 1
            
        print("Danh sách hashtag ban đầu:", hashtag_string)
        print("Số lượng hashtag:", total_hashtag)
        
        print("Mô tả video chữ thường:", video_desc.strip().lower())
        print("Mô tả video chữ hoa:", video_desc.strip().upper())

    elif choice == 2:
        print("\n--- CHỨC NĂNG 2: CHUẨN HÓA TÊN TÀI KHOẢN TIKTOK ---")
        print("Tên tài khoản ban đầu:", username)
        print("Tên tài khoản sau khi được chuẩn hoá: @" + username.strip().lower())

    elif choice == 3:
        print("\n--- CHỨC NĂNG 3: KIỂM TRA HASHTAG HỢP LỆ ---")
        new_hashtag = input("Nhập một hashtag cần kiểm tra: ").strip()
        
        if len(new_hashtag) == 0:
            print("Kết quả không hợp lệ: Hashtag không được rỗng")
        elif new_hashtag.startswith("#") == False:
            print("Kết quả không hợp lệ: Hashtag phải bắt đầu bằng ký tự #")
        elif " " in new_hashtag:
            print("Kết quả không hợp lệ: Hashtag không được chứa khoảng trắng")
        elif len(new_hashtag) < 2:
            print("Kết quả không hợp lệ: Hashtag phải có ít nhất 2 ký tự, bao gồm cả ký tự #")
        else:
            valid = True
            for character in new_hashtag[1:]:
                if character.isalnum() == False and character != "_":
                    valid = False
                    
            if valid == True:
                print("Hashtag hợp lệ")
                if hashtag_string.strip() == "":
                    hashtag_string = new_hashtag
                else:
                    hashtag_string = hashtag_string + ", " + new_hashtag
                print("Danh sách hashtag hiện tại sau khi thêm:", hashtag_string)
            else:
                print("Kết quả không hợp lệ: Hashtag chỉ dùng chữ cái, chữ số hoặc dấu gạch dưới sau ký tự #")
            
    elif choice == 4:
        print("\n--- CHỨC NĂNG 4: TÌM KIẾM VÀ THAY THẾ ---")
        word_need_search = input("Nhập từ khóa cần tìm: ")
        replay_word = input("Nhập từ khóa thay thế: ")
        
        if word_need_search in video_desc:
            print("Tìm thấy từ khóa!")
            print("Số lần xuất hiện:", video_desc.count(word_need_search))
            
            video_desc = video_desc.replace(word_need_search, replay_word)
            print("Mô tả sau khi thay thế:", video_desc)
        else:
            print("Không tìm thấy từ khóa trong mô tả.")

    elif choice == 5:
        print("Thoát chương trình")
        break