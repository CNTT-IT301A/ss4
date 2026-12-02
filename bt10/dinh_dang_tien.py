def format_money(amount):
    """Định dạng số nguyên theo nhóm ba chữ số, ngăn cách bằng dấu chấm."""
    is_negative = amount < 0
    absolute_amount = -amount if is_negative else amount
    groups = []

    def append_groups(value):
        # Trường hợp cơ sở: nhóm đầu tiên không cần thêm số 0 ở bên trái.
        if value < 1000:
            groups.append(str(value))
            return

        # Phần ghép: xử lý phần đầu trước, rồi thêm nhóm ba chữ số cuối.
        append_groups(value // 1000)
        last_group = value % 1000
        if last_group < 10:
            groups.append("00" + str(last_group))
        elif last_group < 100:
            groups.append("0" + str(last_group))
        else:
            groups.append(str(last_group))

    append_groups(absolute_amount)
    formatted_amount = ".".join(groups)
    if is_negative:
        return "-" + formatted_amount
    return formatted_amount


def receipt_line(name, amount):
    """Tạo một dòng biên lai với tên người nhận đã chuẩn hóa."""
    normalized_name = " ".join(name.split())
    if not normalized_name:
        normalized_name = "Không rõ người nhận"
    return "Chuyển tiền cho " + normalized_name + ": " + format_money(amount) + "đ"


if __name__ == "__main__":
    sample_amounts = [
        0,
        950,
        1000,
        1005,
        45000,
        1234567,
        1000005,
        2500000000,
        -1500000,
    ]
    for sample_amount in sample_amounts:
        print(format_money(sample_amount))
    print(receipt_line("  Nguyễn   Văn An  ", 1005000))
    print(receipt_line("   ", 20000))
