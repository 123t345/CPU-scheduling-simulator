"""
Demo script showing Priority Scheduling
"""
from algorithms.priority import priority_schedule
from utils import display_gantt_chart, display_metrics

# Test Priority Scheduling with example processes
print("="*60)
print("Priority Scheduling Demo")
print("="*60)

processes = [
    [1, 0, 4, 2],      # PID=1, Arrival=0, Burst=4, Priority=2
    [2, 1, 3, 1],      # PID=2, Arrival=1, Burst=3, Priority=1 (highest)
    [3, 2, 5, 3],      # PID=3, Arrival=2, Burst=5, Priority=3 (lowest)
    [4, 3, 2, 1]       # PID=4, Arrival=3, Burst=2, Priority=1 (highest)
]

print("\nEntered processes:")
print("(Lower priority number = Higher priority = Executes first)")
for pid, arrival, burst, priority in processes:
    print(f"  PID={pid}, Arrival={arrival}, Burst={burst}, Priority={priority}")

print("\n" + "="*60)
print("PRIORITY Scheduling:")
print("="*60)
priority_schedule_result, priority_output = priority_schedule(processes)
display_gantt_chart(priority_schedule_result)
display_metrics(processes, priority_output)

print("\n" + "="*60)
print("Explanation:")
print("="*60)
print("Priority 1: Highest priority (executes first)")
print("Priority 2: Medium priority")
print("Priority 3: Lowest priority")
print("\nIn this example:")
print("- P2 (priority 1) arrives at t=1 and preempts P1")
print("- P4 (priority 1) arrives at t=3 and preempts P3")
print("- P1 (priority 2) executes when no higher priority process is ready")
print("- P3 (priority 3) executes last (lowest priority)")
