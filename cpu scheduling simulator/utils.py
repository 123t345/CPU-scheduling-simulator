def get_user_processes(include_priority=False):
    """Get process information from user input
    
    include_priority: If True, ask for priority; if False, use standard format
    """
    processes = []
    
    print("\n" + "="*50)
    print("CPU Scheduling Simulator - Process Input")
    print("="*50)
    
    if include_priority:
        print("Enter process details (PID, Arrival Time, Burst Time, Priority)")
        print("Priority: 1=highest, 2=medium, 3=lowest (lower number = higher priority)")
    else:
        print("Enter process details (PID, Arrival Time, Burst Time)")
    
    print("Type 'done' when finished\n")
    
    while True:
        try:
            user_input = input(f"Process {len(processes) + 1}: ").strip()
            
            if user_input.lower() == "done":
                if len(processes) == 0:
                    print("Error: Please enter at least one process")
                    continue
                break
            
            parts = user_input.split()
            
            if include_priority:
                if len(parts) != 4:
                    print("Error: Enter exactly 4 values (PID, Arrival Time, Burst Time, Priority)")
                    continue
                
                pid = int(parts[0])
                arrival = int(parts[1])
                burst = int(parts[2])
                priority = int(parts[3])
                
                if burst <= 0 or arrival < 0 or priority <= 0:
                    print("Error: Arrival time must be >= 0, Burst and Priority must be > 0")
                    continue
                
                processes.append([pid, arrival, burst, priority])
                print(f"Added: PID={pid}, Arrival={arrival}, Burst={burst}, Priority={priority}")
            else:
                if len(parts) != 3:
                    print("Error: Enter exactly 3 values (PID, Arrival Time, Burst Time)")
                    continue
                
                pid = int(parts[0])
                arrival = int(parts[1])
                burst = int(parts[2])
                
                if burst <= 0 or arrival < 0:
                    print("Error: Arrival time must be >= 0 and Burst time must be > 0")
                    continue
                
                processes.append([pid, arrival, burst])
                print(f"Added: PID={pid}, Arrival={arrival}, Burst={burst}")
            
        except ValueError:
            print("Error: Please enter valid integers")
    
    return processes


def display_gantt_chart(schedule):
    """Display Gantt chart visualization for a schedule
    
    schedule: list of tuples (pid, start_time, finish_time)
    """
    if not schedule:
        return
    
    print("\nGantt Chart:")
    print("-" * 60)
    
    # Print process boxes
    for pid, start, finish in schedule:
        box_width = finish - start
        spaces_before = start * 2
        print(" " * spaces_before + "[" + str(pid).center(box_width * 2 - 2) + "]", end="")
    print()
    
    # Print time axis
    max_time = schedule[-1][2]
    time_range = ""
    for i in range(max_time + 1):
        time_range += str(i).ljust(2)
    print(time_range)
    print("-" * 60)


def display_metrics(processes, schedule_output):
    """Display performance metrics
    
    schedule_output: list of tuples (pid, arrival, burst, start, finish, waiting, turnaround)
                     OR (pid, arrival, burst, priority, start, finish, waiting, turnaround)
    """
    if not schedule_output:
        return
    
    total_waiting = 0
    total_turnaround = 0
    
    for item in schedule_output:
        # Handle both regular and priority scheduling output
        if len(item) == 7:
            # Regular scheduling: (pid, arrival, burst, start, finish, waiting, turnaround)
            waiting = item[5]
            turnaround = item[6]
        else:
            # Priority scheduling: (pid, arrival, burst, priority, start, finish, waiting, turnaround)
            waiting = item[6]
            turnaround = item[7]
        
        total_waiting += waiting
        total_turnaround += turnaround
    
    avg_waiting = total_waiting / len(schedule_output)
    avg_turnaround = total_turnaround / len(schedule_output)
    
    print("\nPerformance Metrics:")
    print("-" * 40)
    print(f"Total Processes: {len(schedule_output)}")
    print(f"Average Waiting Time: {avg_waiting:.2f}")
    print(f"Average Turnaround Time: {avg_turnaround:.2f}")
    if len(schedule_output[0]) == 7:
        cpu_time = schedule_output[-1][4]
    else:
        cpu_time = schedule_output[-1][5]
    print(f"Total CPU Time: {cpu_time}")
    print("-" * 40)
