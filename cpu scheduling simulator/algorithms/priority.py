def priority_schedule(processes):
    """Priority Scheduling Algorithm
    Lower priority number = Higher priority (executes first)
    
    Process format: [pid, arrival_time, burst_time, priority]
    """
    # Sort by arrival time without lambda
    sorted_processes = []
    for process in processes:
        sorted_processes.append(process)
    
    for i in range(len(sorted_processes)):
        for j in range(i + 1, len(sorted_processes)):
            if sorted_processes[i][1] > sorted_processes[j][1]:
                sorted_processes[i], sorted_processes[j] = sorted_processes[j], sorted_processes[i]
    
    completed = []
    ready_queue = []
    current_time = 0
    schedule = []
    output_data = []
    
    print("PID\tArrival\tBurst\tPriority\tStart\tFinish\tWaiting\tTurnaround")
    
    while len(completed) < len(sorted_processes):
        # Add all arrived processes to ready queue
        for p in sorted_processes:
            if p not in completed and p not in ready_queue and p[1] <= current_time:
                ready_queue.append(p)
        
        if ready_queue:
            # Pick process with highest priority (lowest priority number)
            min_idx = 0
            for i in range(1, len(ready_queue)):
                if ready_queue[i][3] < ready_queue[min_idx][3]:
                    min_idx = i
                # If same priority, use FCFS (arrival time)
                elif ready_queue[i][3] == ready_queue[min_idx][3]:
                    if ready_queue[i][1] < ready_queue[min_idx][1]:
                        min_idx = i
            
            process = ready_queue.pop(min_idx)
            pid, arrival, burst, priority = process
            start_time = max(current_time, arrival)
            finish_time = start_time + burst
            waiting_time = start_time - arrival
            turnaround_time = finish_time - arrival
            print(f"{pid}\t{arrival}\t{burst}\t{priority}\t\t{start_time}\t{finish_time}\t{waiting_time}\t{turnaround_time}")
            schedule.append((pid, start_time, finish_time))
            output_data.append((pid, arrival, burst, priority, start_time, finish_time, waiting_time, turnaround_time))
            current_time = finish_time
            completed.append(process)
        else:
            current_time += 1
    
    return schedule, output_data
