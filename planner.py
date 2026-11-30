start_time = input("Enter start-time: ")
    try:
        count = int(input("Enter the number of tasks: "))
        tasks = {}
        for _ in range(count):
            name = input("Name: ")
            duration = int(input("Duration: "))
            if duration < 0:
                raise ValueError("Invalid duration")
            tasks[name] = duration
        print(tasks)
    except ValueError:
        print("invalid input")
