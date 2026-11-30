def parse_start_time(start_time: str) -> int:
    parts = start_time.strip().split(":")
    if len(parts) != 2:
        raise ValueError("Start time must be HH:MM")
    hours = int(parts[0])
    minutes = int(parts[1])
    if not (0 <= hours <= 12 and 0 <= minutes <= 59):
        raise ValueError("Invalid start time")
    return hours * 60 + minutes


def format_minutes(total_minutes: int) -> str:
    wrapped = total_minutes % (24 * 60)
    hours = wrapped // 60
    mins = wrapped % 60
    return f"{hours:02d}:{mins:02d}"


def build_schedule(start_time: str, raw_tasks: list[tuple[str, object]]) -> dict:
    current = parse_start_time(start_time)
    start_total = current
    seen_names: set[str] = set()
    cleaned_tasks: list[tuple[str, int]] = []

    for raw_name, raw_duration in raw_tasks:
        name = str(raw_name).strip()
        if not name:
            continue

        try:
            duration = int(raw_duration)
        except (TypeError, ValueError) as exc:
            raise ValueError("Invalid duration") from exc

        if duration < 0:
            raise ValueError("Invalid duration")

        key = name.lower()
        if key in seen_names:
            continue
        seen_names.add(key)
        cleaned_tasks.append((name, duration))

    if not cleaned_tasks:
        raise ValueError("Add at least one task")

    blocks = []
    total_minutes = 0
    for name, duration in cleaned_tasks:
        end = current + duration
        blocks.append({
            "start": format_minutes(current),
            "end": format_minutes(end),
            "task": name,
            "minutes": duration,
        })
        current = end
        total_minutes += duration

    return {
        "blocks": blocks,
        "total_minutes": total_minutes,
        "end_time": format_minutes(start_total + total_minutes),
    }


if __name__ == "__main__":
    # 1. Normal input
    print(build_schedule("12:00", [("piano", 20), ("eat", 10)]))

    # 2. Uneven / duplicate / blank
    print(build_schedule("10:00", [("dance", 25), ("dance", 25), ("   ", 15)]))

    # 3. Smallest valid input
    print(build_schedule("11:00", [("check", 1)]))

    # 4. Empty input
    for bad_tasks in ([], [("   ", 10)]):
        try:
            build_schedule("13:00", bad_tasks)
        except ValueError as err:
            print("Empty test:", err)

    # 5. Invalid start time and invalid duration
    for bad_start in ("34:00", "hh:mm"):
        try:
            build_schedule(bad_start, [("ride", 15)])
        except ValueError as err:
            print("Start time test:", err)

    for bad_dur in ([("clean up", -10)], [("drink", "abc")]):
        try:
            build_schedule("12:00", bad_dur)
        except ValueError as err:
            print("Duration test:", err)
