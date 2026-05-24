# Tạo biến lưu trữ số lượng tồn kho
qty_laptop = 0
qty_phone = 0
qty_tablet = 0
choice=0
items=0
while True:
  print('--- MENU QUẢN LÍ KHO ---')
  print('1.Xem báo cáo tồn kho')
  print('2.Nhập kho')
  print('3.Xuất kho')
  print('4.Cảnh báo hàng tồn kho thấp')
  print('5.Thoát chương trình')
  print('----------------------------')
  choice = int(input('Mời nhập vào lựa chọn: '))
  if choice == 1:
    print(f'Laptop {qty_laptop}:',end=' ')
    for i in range(qty_laptop):
      print("*",end=' ')
    print(' ')
    print(f'Phone {qty_phone}:',end=' ')
    for i in range(qty_phone):
      print("*",end=' ')
    print(' ')
    print(f'tablet {qty_tablet}:',end=' ')
    for i in range(qty_tablet):
      print("*",end=' ')
    print(' ')
  elif choice == 2:
    items = int(input('Bạn muốn nhập hàng nào (1-Laptop, 2-Phone, 3-Tablet): '))
    if items == 1:
      quantity=int(input('Nhập số lượng cần thêm của laptop: '))
      if quantity < 0:
        print("Không thể nhập số âm")
        print(' ')
        continue
      qty_laptop+=quantity
      print(f'Đã thêm {qty_laptop} laptop!!!')
      print(' ')
    if items == 2:
      quantity=int(input('Nhập số lượng cần thêm của phone: '))
      if quantity > 0:
        print("Không thể nhập số âm")
        print(' ')
        continue
      qty_phone+=quantity
      print(f'Đã thêm {qty_phone} phone!!!')
      print(' ')
    if items == 3:
      quantity=int(input('Nhập số lượng cần thêm của tablet: '))
      if quantity > 0:
        print("Không thể nhập số âm")
        print(' ')
        continue
      qty_tablet+=quantity
      print(f'Đã thêm {qty_tablet} tablet!!!')
      print(' ')
    else:
      print('Dữ liệu nhập vào không hợp lệ!!')
      print(' ')
  elif choice == 3:
      items = int(input('Bạn muốn xuất hàng nào (1-Laptop, 2-Phone, 3-Tablet): '))
      if items == 1:
        quantity=int(input(f'Nhập số lượng cần xuất của laptop(trong kho còn {qty_laptop} sản phẩm): '))
        if quantity > qty_laptop:
          print('Không đủ hàng!!!')
          print(' ')
          continue
        qty_laptop-=quantity
        print(f'Đã xuất {quantity} laptop!!!')
        print(' ')
      if items == 2:
        quantity=int(input(f'Nhập số lượng cần xuất của phone(trong kho còn {qty_phone} sản phẩm): '))
        if quantity > qty_phone:
          print('Không đủ hàng!!!')
          print(' ')
          continue
        qty_phone-=quantity
        print(f'Đã xuất {quantity} phone!!!')
        print(' ')
      if items == 3:
        quantity=int(input(f'Nhập số lượng cần xuất của tablet(trong kho còn {qty_tablet} sản phẩm): '))
        if quantity > qty_tablet:
          print('Không đủ hàng!!!')
          print(' ')
          continue
        qty_tablet-=quantity
        print(f'Đã xuất {quantity} tablet!!!')
        print(' ')
      else:
        print('Dữ liệu nhập vào không hợp lệ!!!')
        print(' ')
  elif choice == 4:
    if qty_laptop < 10:
      print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {qty_laptop} sản phẩm)")
    if qty_phone < 10:
      print(f"[CẢNH BÁO] Mặt hàng phone sắp hết (Chỉ còn {qty_phone} sản phẩm)")
    if qty_tablet < 10:
      print(f"[CẢNH BÁO] Mặt hàng Tablet sắp hết (Chỉ còn {qty_tablet} sản phẩm)")
  elif choice == 5:
    print('Hẹn gặp lại')
    break

  else:
    print('Dữ liệu nhập vào không hợp lệ!!!')
    print(' ')