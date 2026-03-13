def fcfs_schedule(processes):
    # Sort by arrival time without lambda
    sorted_processes = []
    for process in processes:
        sorted_processes.append(process)
    
    for i in range(len(sorted_processes)):
        for j in range(i + 1, len(sorted_processes)):
            if sorted_processes[i][1] > sorted_processes[j][1]:
                sorted_processes[i], sorted_processes[j] = sorted_processes[j], sorted_processes[i]
    
    current_time = 0
    schedule = []
    output_data = []
    
    for process in sorted_processes:
        pid, arrival, burst = process
        start_time = max(current_time, arrival)
        finish_time = start_time + burst
        waiting_time = start_time - arrival
        turnaround_time = finish_time - arrival
        print(f"Process {pid}: Start = {start_time}, Finish = {finish_time}")
        schedule.append((pid, start_time, finish_time))
        output_data.append((pid, arrival, burst, start_time, finish_time, waiting_time, turnaround_time))
        current_time = finish_time
    
    return schedule, output_data