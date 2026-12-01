def parse_hour(text: str) -> int | None:
    if not isinstance(text, str):
        return None

    cleaned = text.strip()

    if len(cleaned) != 5 or cleaned[2] != ":":
        return None

    hour_str = cleaned[:2]
    minute_str = cleaned[3:]

    if not (hour_str.isascii() and hour_str.isdigit() and minute_str.isascii() and minute_str.isdigit()):
        return None

    hour = int(hour_str)
    minute = int(minute_str)

    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        return None

    return hour


def count_by_hour(times) -> tuple[list[int], int]:
    counts = [0] * 24
    invalid_count = 0

    for item in times:
        hour = parse_hour(item)
        if hour is None:
            invalid_count += 1
        else:
            counts[hour] += 1

    return counts, invalid_count


def peak_hour_message(times) -> str:
    counts, invalid_count = count_by_hour(times)

    best_hour = -1
    max_orders = 0

    for hour in range(24):
        if counts[hour] > max_orders:
            max_orders = counts[hour]
            best_hour = hour

    if best_hour == -1 or max_orders == 0:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid_count} dòng lỗi."

    start_label = f"{best_hour:02d}:00"
    end_label = f"{best_hour:02d}:59"
    return f"Giờ cao điểm: {start_label} - {end_label} ({max_orders} đơn). Bỏ qua {invalid_count} dòng lỗi."


if __name__ == "__main__":
    sample_times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "20:01", "07:60", "abc"]
    sample_counts, sample_errors = count_by_hour(sample_times)

    print(f'parse_hour(" 09:05 "): {parse_hour(" 09:05 ")} | parse_hour("24:10"): {parse_hour("24:10")}')
    print(f"Số đơn lúc 20 giờ: {sample_counts[20]} | số dòng lỗi: {sample_errors}")
    print(peak_hour_message(sample_times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:10", "00:45", "12:00", "12:30"]))
    print(peak_hour_message(["24:10", "9:05"]))
    print(peak_hour_message([]))
