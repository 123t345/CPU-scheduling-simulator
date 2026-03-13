from algorithms.fcfs import fcfs_schedule
from algorithms.sjf import sjf_schedule
from algorithms.rr import rr_schedule
from algorithms.priority import priority_schedule
from utils import get_user_processes, display_gantt_chart, display_metrics

def display_menu():
    """Display the main menu"""
    print("\n" + "="*50)
    print("CPU Scheduling Simulator")
    print("="*50)
    print("1. Use example processes (standard algorithms)")
    print("2. Enter custom processes (standard algorithms)")
    print("3. Enter custom processes with PRIORITY SCHEDULING")
    print("4. Exit")
    print("="*50)
    return input("Select option (1-4): ").strip()

def run_algorithm(name, schedule, output_data):
    """Run and display algorithm results"""
    print(f"\n{name}:")
    print("-" * 60)
    display_gantt_chart(schedule)
    display_metrics(None, output_data)

def main():
    while True:
        choice = display_menu()
        
        if choice == "1":
            print("\nUsing example processes...")
            processes = [
                [1, 0, 5],
                [2, 1, 3],
                [3, 2, 8],
                [4, 3, 6]
            ]
            priority_scheduling = False
        elif choice == "2":
            processes = get_user_processes(include_priority=False)
            priority_scheduling = False
        elif choice == "3":
            processes = get_user_processes(include_priority=True)
            priority_scheduling = True
        elif choice == "4":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid option. Try again.")
            continue
        
        if not processes:
            continue
        
        if priority_scheduling:
            # Run Priority Scheduling only
            print("\n" + "="*60)
            print("PRIORITY Scheduling:")
            print("="*60)
            priority_schedule_result, priority_output = priority_schedule(processes)
            display_gantt_chart(priority_schedule_result)
            display_metrics(processes, priority_output)
        else:
            # Run all standard scheduling algorithms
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
        
        again = input("\n\nRun another simulation? (yes/no): ").strip().lower()
        if again != "yes":
            print("Exiting... Goodbye!")
            break

if __name__ == "__main__":
    main()