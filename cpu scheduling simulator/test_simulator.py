"""
Test script for CPU Scheduling Simulator
"""
from algorithms.fcfs import fcfs_schedule
from algorithms.sjf import sjf_schedule
from algorithms.rr import rr_schedule
from utils import display_gantt_chart, display_metrics

# Example process list: [process_id, arrival_time, burst_time]
processes = [
    [1, 0, 5],
    [2, 1, 3],
    [3, 2, 8],
    [4, 3, 6]
]

print("="*60)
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
