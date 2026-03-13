"""
Demo script showing user input feature
"""
from algorithms.fcfs import fcfs_schedule
from algorithms.sjf import sjf_schedule
from algorithms.rr import rr_schedule
from utils import display_gantt_chart, display_metrics

# Simulating user input
print("="*50)
print("CPU Scheduling Simulator - User Input Demo")
print("="*50)

processes = [
    [1, 0, 4],
    [2, 1, 2],
    [3, 2, 5]
]

print("Entered processes:")
for pid, arrival, burst in processes:
    print(f"  PID={pid}, Arrival={arrival}, Burst={burst}")

print("\n" + "="*60)
print("FCFS Scheduling:")
print("="*60)
fcfs_schedule_result, fcfs_output = fcfs_schedule(processes)
display_gantt_chart(fcfs_schedule_result)
display_metrics(processes, fcfs_output)

print("\n" + "="*60)
print("SJF Scheduling:")
print("="*60)
sjf_schedule_result, sjf_output = sjf_schedule(processes)
display_gantt_chart(sjf_schedule_result)
display_metrics(processes, sjf_output)

print("\n" + "="*60)
print("Round Robin Scheduling (Time Quantum = 2):")
print("="*60)
rr_schedule_result, rr_output = rr_schedule(processes, 2)
display_gantt_chart(rr_schedule_result)
display_metrics(processes, rr_output)
