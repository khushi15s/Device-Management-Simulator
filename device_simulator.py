# DEVICE MANAGEMENT SIMULATOR
# Operating System Mini Project

devices = {
    "Printer": {"allocated_to": None},
    "Scanner": {"allocated_to": None},
    "Disk": {"allocated_to": None},
}

waiting_queues = {
    "Printer": [],
    "Scanner": [],
    "Disk": [],
}

buffers = []
spool_queue = []

def show_devices():
    print("\n--- DEVICE STATUS ---")
    for name, info in devices.items():
        if info["allocated_to"] is None:
            print(f"{name}: Available")
        else:
            print(f"{name}: Allocated to {info['allocated_to']}")

def allocate_device():
    device = input("Enter device (Printer/Scanner/Disk): ").title()
    process = input("Enter process ID (e.g., P1): ").upper()
    if device not in devices:
        print("Invalid device!")
        return
    if devices[device]["allocated_to"] is None:
        devices[device]["allocated_to"] = process
        print(f"{device} allocated to {process} successfully!")
    else:
        waiting_queues[device].append(process)
        print(f"{device} is busy.")
        print(f"{process} added to waiting queue.")

def release_device():
    device = input("Enter device to release (Printer/Scanner/Disk): ").title()
    if device not in devices:
        print("Invalid device!")
        return
    if devices[device]["allocated_to"] is None:
        print("Device is already free.")
        return
    completed_process = devices[device]["allocated_to"]
    print(f"{completed_process} released {device}.")

    if waiting_queues[device]:
        next_process = waiting_queues[device].pop(0)
        devices[device]["allocated_to"] = next_process
        print(f"{next_process} automatically allocated {device}.")
    else:
        devices[device]["allocated_to"] = None
        print(f"{device} is now available.")

def show_queues():
    print("\n--- WAITING QUEUES ---")
    for device, queue in waiting_queues.items():
        print(f"{device}: {queue}")

def add_buffer():
    data = input("Enter data to store in buffer: ")
    buffers.append(data)
    print("Data added to buffer successfully!")

def process_buffer():
    if not buffers:
        print("Buffer is empty!")
        return

    data = buffers.pop(0)
    print(f"Processing buffered data: {data}")
    print("Buffer data processed successfully!")

def show_buffer():
    print("\n--- BUFFER CONTENTS ---")
    if not buffers:
        print("Buffer is empty.")
    else:
        for i, data in enumerate(buffers, start=1):
            print(f"{i}. {data}")

def add_print_job():
    job = input("Enter print job name: ")
    spool_queue.append(job)
    print(f"Print job '{job}' added to spool queue.")

def process_print_job():
    if not spool_queue:
        print("No print jobs available.")
        return

    job = spool_queue.pop(0)
    print(f"Printing: {job}")
    print("Print job completed!")

def show_spool_queue():
    print("\n--- SPOOLING QUEUE ---")
    if not spool_queue:
        print("No pending print jobs.")
    else:
        for i, job in enumerate(spool_queue, start=1):
            print(f"{i}. {job}")

def menu():
    while True:
        print("\n================================")
        print("   DEVICE MANAGEMENT SIMULATOR")
        print("================================")
        print("1. View Device Status")
        print("2. Allocate Device")
        print("3. Release Device")
        print("4. View Waiting Queues")
        print("5. Add Data to Buffer")
        print("6. Process Buffer")
        print("7. View Buffer")
        print("8. Add Print Job (Spooling)")
        print("9. Process Print Job")
        print("10. View Spool Queue")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            show_devices()
        elif choice == "2":
            allocate_device()
        elif choice == "3":
            release_device()
        elif choice == "4":
            show_queues()
        elif choice == "5":
            add_buffer()
        elif choice == "6":
            process_buffer()
        elif choice == "7":
            show_buffer()
        elif choice == "8":
            add_print_job()
        elif choice == "9":
            process_print_job()
        elif choice == "10":
            show_spool_queue()
        elif choice == "0":
            print("Exiting Device Management Simulator...")
            break
        else:
            print("Invalid choice! Try again.")

menu()