from collections import deque

def rr_schedule(processes, time_quantum):
    # Sort by arrival time without lambda
    sorted_processes = []
    for process in processes:
        sorted_processes.append(process)
    
    for i in range(len(sorted_processes)):
        for j in range(i + 1, len(sorted_processes)):
            if sorted_processes[i][1] > sorted_processes[j][1]:
                sorted_processes[i], sorted_processes[j] = sorted_processes[j], sorted_processes[i]
    
    queue = deque()
    remaining_burst = {}
    start_time = {}
    finish_time = {}
    current_time = 0
    completed = []
    schedule = []
    output_data = []
    
    # Initialize remaining burst times
    for process in sorted_processes:
        remaining_burst[process[0]] = process[2]
    
    print("PID\tArrival\tBurst\tStart\tFinish\tWaiting\tTurnaround")
    
    while len(completed) < len(sorted_processes):
        # Add newly arrived processes to queue
        for p in sorted_processes:
            pid, arrival, burst = p
            if arrival <= current_time and pid not in queue and pid not in completed:
                queue.append(pid)
        
        if queue:
            pid = queue.popleft()
            
            # Find original process information
            original_process = None
            for p in sorted_processes:
                if p[0] == pid:
                    original_process = p
                    break
            
            arrival = original_process[1]
            burst = original_process[2]
            
            if pid not in start_time:
                start_time[pid] = current_time
            
            exec_time = min(time_quantum, remaining_burst[pid])
            current_time += exec_time
            remaining_burst[pid] -= exec_time
            
            if remaining_burst[pid] > 0:
                queue.append(pid)
            else:
                finish_time[pid] = current_time
                waiting_time = finish_time[pid] - arrival - burst
                turnaround_time = finish_time[pid] - arrival
                print(f"{pid}\t{arrival}\t{burst}\t{start_time[pid]}\t{finish_time[pid]}\t{waiting_time}\t{turnaround_time}")
                schedule.append((pid, start_time[pid], finish_time[pid]))
                output_data.append((pid, arrival, burst, start_time[pid], finish_time[pid], waiting_time, turnaround_time))
                completed.append(pid)
        else:
            current_time += 1
    
    return schedule, output_data