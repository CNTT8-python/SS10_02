playlist = []

while True:
    print("\n1. Them bai hat")
    print("2. Xem danh sach")
    print("3. Xoa bai hat")
    print("4. Sap xep / Trich xuat")
    print("5. Thoat")

    choice = input("Nhap lua chon: ")

    if choice == "1":
        song = input("Nhap ten bai hat: ")
        playlist.append(song)
        print("Da them bai hat")

    elif choice == "2":
        if len(playlist) == 0:
            print("Danh sach phat hien dang trong!")
        else:
            for i in range(len(playlist)):
                print(i + 1, ".", playlist[i])

    elif choice == "3":
        if len(playlist) == 0:
            print("Danh sach phat hien dang trong!")
        else:
            song = input("Nhap ten bai hat can xoa: ")

            if song in playlist:
                playlist.remove(song)
                print("Da xoa bai hat")
            else:
                print("Khong tim thay bai hat trong danh sach phat.")

    elif choice == "4":
        if len(playlist) == 0:
            print("Danh sach phat hien dang trong!")
        else:
            print("1. Sap xep A-Z")
            print("2. Hien thi 3 bai dau")

            sub = input("Nhap lua chon: ")

            if sub == "1":
                playlist.sort()

                for i in range(len(playlist)):
                    print(i + 1, ".", playlist[i])

            elif sub == "2":
                for i in range(min(3, len(playlist))):
                    print(i + 1, ".", playlist[i])

    elif choice == "5":
        print("Cam on ban da su dung dich vu. Tam biet!")
        break

    else:
        print("Lua chon khong hop le!")