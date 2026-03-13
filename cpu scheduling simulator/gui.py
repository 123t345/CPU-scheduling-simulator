import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from algorithms.fcfs import fcfs_schedule
from algorithms.sjf import sjf_schedule
from algorithms.rr import rr_schedule
from algorithms.priority import priority_schedule
import csv
from datetime import datetime


class CPUSchedulerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("CPU Scheduling Simulator")
        self.root.geometry("1200x800")
        self.root.resizable(True, True)
        
        # Data storage
        self.processes = []
        self.schedule_results = {}
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the GUI layout"""
        # Create main frames
        self.main_frame = ttk.Frame(self.root)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left panel - Input
        self.left_frame = ttk.LabelFrame(self.main_frame, text="Process Input", padding=10)
        self.left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        # Right panel - Output
        self.right_frame = ttk.LabelFrame(self.main_frame, text="Results", padding=10)
        self.right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5)
        
        self.setup_input_panel()
        self.setup_output_panel()
    
    def setup_input_panel(self):
        """Setup input panel components"""
        # Process list display
        ttk.Label(self.left_frame, text="Processes:").pack(anchor=tk.W, pady=(0, 5))
        
        # Treeview for processes
        self.process_tree = ttk.Treeview(
            self.left_frame, 
            columns=("PID", "Arrival", "Burst", "Priority"),
            height=8,
            show="headings"
        )
        self.process_tree.column("PID", width=50)
        self.process_tree.column("Arrival", width=70)
        self.process_tree.column("Burst", width=70)
        self.process_tree.column("Priority", width=70)
        
        self.process_tree.heading("PID", text="PID")
        self.process_tree.heading("Arrival", text="Arrival")
        self.process_tree.heading("Burst", text="Burst")
        self.process_tree.heading("Priority", text="Priority")
        
        self.process_tree.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Input fields
        input_frame = ttk.Frame(self.left_frame)
        input_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(input_frame, text="PID:").pack(side=tk.LEFT, padx=5)
        self.pid_entry = ttk.Entry(input_frame, width=10)
        self.pid_entry.pack(side=tk.LEFT, padx=5)
        
        ttk.Label(input_frame, text="Arrival:").pack(side=tk.LEFT, padx=5)
        self.arrival_entry = ttk.Entry(input_frame, width=10)
        self.arrival_entry.pack(side=tk.LEFT, padx=5)
        
        ttk.Label(input_frame, text="Burst:").pack(side=tk.LEFT, padx=5)
        self.burst_entry = ttk.Entry(input_frame, width=10)
        self.burst_entry.pack(side=tk.LEFT, padx=5)
        
        ttk.Label(input_frame, text="Priority:").pack(side=tk.LEFT, padx=5)
        self.priority_entry = ttk.Entry(input_frame, width=10)
        self.priority_entry.pack(side=tk.LEFT, padx=5)
        
        # Buttons
        button_frame = ttk.Frame(self.left_frame)
        button_frame.pack(fill=tk.X, pady=10)
        
        ttk.Button(button_frame, text="Add Process", command=self.add_process).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Remove Selected", command=self.remove_process).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Clear All", command=self.clear_processes).pack(side=tk.LEFT, padx=5)
        
        # Example buttons
        example_frame = ttk.LabelFrame(self.left_frame, text="Load Example", padding=5)
        example_frame.pack(fill=tk.X, pady=10)
        
        ttk.Button(example_frame, text="Small (3 processes)", command=self.load_example_small).pack(side=tk.LEFT, padx=5)
        ttk.Button(example_frame, text="Large (4 processes)", command=self.load_example_large).pack(side=tk.LEFT, padx=5)
        
        # Algorithm selection
        algo_frame = ttk.LabelFrame(self.left_frame, text="Select Algorithms", padding=5)
        algo_frame.pack(fill=tk.X, pady=10)
        
        self.fcfs_var = tk.BooleanVar(value=True)
        self.sjf_var = tk.BooleanVar(value=True)
        self.rr_var = tk.BooleanVar(value=True)
        self.priority_var = tk.BooleanVar(value=False)
        
        ttk.Checkbutton(algo_frame, text="FCFS", variable=self.fcfs_var).pack(anchor=tk.W)
        ttk.Checkbutton(algo_frame, text="SJF", variable=self.sjf_var).pack(anchor=tk.W)
        ttk.Checkbutton(algo_frame, text="Round Robin", variable=self.rr_var).pack(anchor=tk.W)
        ttk.Checkbutton(algo_frame, text="Priority", variable=self.priority_var).pack(anchor=tk.W)
        
        # Time quantum for RR
        rr_quantum_frame = ttk.Frame(algo_frame)
        rr_quantum_frame.pack(fill=tk.X, pady=5)
        ttk.Label(rr_quantum_frame, text="RR Time Quantum:").pack(side=tk.LEFT, padx=5)
        self.quantum_entry = ttk.Entry(rr_quantum_frame, width=5)
        self.quantum_entry.insert(0, "2")
        self.quantum_entry.pack(side=tk.LEFT, padx=5)
        
        # Run button
        ttk.Button(self.left_frame, text="Run Simulation", command=self.run_simulation).pack(fill=tk.X, pady=10)
    
    def setup_output_panel(self):
        """Setup output panel components"""
        # Notebook for tabs
        self.notebook = ttk.Notebook(self.right_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Create tabs for each algorithm
        self.tabs = {}
        for algo_name in ["FCFS", "SJF", "Round Robin", "Priority"]:
            tab = ttk.Frame(self.notebook)
            self.notebook.add(tab, text=algo_name)
            
            # Text widget for output
            text_widget = tk.Text(tab, wrap=tk.WORD, height=20, width=60, font=("Courier", 9))
            text_widget.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
            
            self.tabs[algo_name] = text_widget
        
        # Export button
        ttk.Button(self.right_frame, text="Export Results to CSV", command=self.export_csv).pack(fill=tk.X, pady=5)
    
    def add_process(self):
        """Add a process to the list"""
        try:
            pid = int(self.pid_entry.get())
            arrival = int(self.arrival_entry.get())
            burst = int(self.burst_entry.get())
            priority = self.priority_entry.get().strip()
            
            if burst <= 0 or arrival < 0:
                messagebox.showerror("Error", "Arrival must be >= 0 and Burst must be > 0")
                return
            
            # Check if priority is needed
            if priority:
                try:
                    priority = int(priority)
                    if priority <= 0:
                        raise ValueError
                    process = [pid, arrival, burst, priority]
                except ValueError:
                    messagebox.showerror("Error", "Priority must be a positive integer")
                    return
            else:
                process = [pid, arrival, burst]
            
            # Check for duplicate PID
            for p in self.processes:
                if p[0] == pid:
                    messagebox.showerror("Error", f"PID {pid} already exists")
                    return
            
            self.processes.append(process)
            self.update_process_display()
            
            # Clear inputs
            self.pid_entry.delete(0, tk.END)
            self.arrival_entry.delete(0, tk.END)
            self.burst_entry.delete(0, tk.END)
            self.priority_entry.delete(0, tk.END)
            self.pid_entry.focus()
            
        except ValueError:
            messagebox.showerror("Error", "Please enter valid integers")
    
    def remove_process(self):
        """Remove selected process"""
        selected = self.process_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a process to remove")
            return
        
        item = selected[0]
        idx = self.process_tree.index(item)
        self.processes.pop(idx)
        self.update_process_display()
    
    def clear_processes(self):
        """Clear all processes"""
        if messagebox.askyesno("Confirm", "Clear all processes?"):
            self.processes = []
            self.update_process_display()
    
    def update_process_display(self):
        """Update the process treeview"""
        for item in self.process_tree.get_children():
            self.process_tree.delete(item)
        
        for process in self.processes:
            if len(process) == 3:
                self.process_tree.insert("", "end", values=(process[0], process[1], process[2], "-"))
            else:
                self.process_tree.insert("", "end", values=(process[0], process[1], process[2], process[3]))
    
    def load_example_small(self):
        """Load small example"""
        self.processes = [
            [1, 0, 4],
            [2, 1, 2],
            [3, 2, 5]
        ]
        self.update_process_display()
    
    def load_example_large(self):
        """Load large example"""
        self.processes = [
            [1, 0, 5],
            [2, 1, 3],
            [3, 2, 8],
            [4, 3, 6]
        ]
        self.update_process_display()
    
    def run_simulation(self):
        """Run the selected algorithms"""
        if not self.processes:
            messagebox.showerror("Error", "Please add at least one process")
            return
        
        # Clear previous results
        for tab in self.tabs.values():
            tab.delete(1.0, tk.END)
        
        self.schedule_results = {}
        
        # Run selected algorithms
        try:
            if self.fcfs_var.get():
                self.run_fcfs()
            
            if self.sjf_var.get():
                self.run_sjf()
            
            if self.rr_var.get():
                self.run_rr()
            
            if self.priority_var.get():
                self.run_priority()
            
            messagebox.showinfo("Success", "Simulation completed successfully!")
        
        except Exception as e:
            messagebox.showerror("Error", f"Simulation failed: {str(e)}")
    
    def run_fcfs(self):
        """Run FCFS algorithm"""
        processes_copy = []
        for p in self.processes:
            processes_copy.append(p[:])
        
        schedule, output = fcfs_schedule(processes_copy)
        self.schedule_results["FCFS"] = (schedule, output)
        
        output_text = self.format_output("FCFS", schedule, output)
        self.tabs["FCFS"].insert(tk.END, output_text)
    
    def run_sjf(self):
        """Run SJF algorithm"""
        processes_copy = []
        for p in self.processes:
            processes_copy.append(p[:])
        
        schedule, output = sjf_schedule(processes_copy)
        self.schedule_results["SJF"] = (schedule, output)
        
        output_text = self.format_output("SJF", schedule, output)
        self.tabs["SJF"].insert(tk.END, output_text)
    
    def run_rr(self):
        """Run Round Robin algorithm"""
        try:
            quantum = int(self.quantum_entry.get())
            if quantum <= 0:
                messagebox.showerror("Error", "Time Quantum must be > 0")
                return
        except ValueError:
            messagebox.showerror("Error", "Invalid Time Quantum value")
            return
        
        processes_copy = []
        for p in self.processes:
            processes_copy.append(p[:])
        
        schedule, output = rr_schedule(processes_copy, quantum)
        self.schedule_results["Round Robin"] = (schedule, output)
        
        output_text = self.format_output(f"Round Robin (Quantum={quantum})", schedule, output)
        self.tabs["Round Robin"].insert(tk.END, output_text)
    
    def run_priority(self):
        """Run Priority algorithm"""
        # Check if any process has priority
        has_priority = all(len(p) == 4 for p in self.processes)
        
        if not has_priority:
            messagebox.showerror("Error", "All processes must have priority for Priority scheduling")
            return
        
        processes_copy = []
        for p in self.processes:
            processes_copy.append(p[:])
        
        schedule, output = priority_schedule(processes_copy)
        self.schedule_results["Priority"] = (schedule, output)
        
        output_text = self.format_output("Priority Scheduling", schedule, output)
        self.tabs["Priority"].insert(tk.END, output_text)
    
    def format_output(self, algo_name, schedule, output_data):
        """Format algorithm output"""
        text = f"{'='*50}\n"
        text += f"{algo_name} Scheduling\n"
        text += f"{'='*50}\n\n"
        
        # Table header
        if len(output_data[0]) == 7:
            text += "PID\tArrival\tBurst\tStart\tFinish\tWaiting\tTurnaround\n"
        else:
            text += "PID\tArrival\tBurst\tPriority\tStart\tFinish\tWaiting\tTurnaround\n"
        
        text += "-" * 70 + "\n"
        
        # Process data
        for item in output_data:
            for val in item:
                text += str(val) + "\t"
            text += "\n"
        
        # Gantt chart
        text += "\n" + self.generate_gantt_text(schedule)
        
        # Metrics
        text += "\n" + self.generate_metrics_text(output_data)
        
        return text
    
    def generate_gantt_text(self, schedule):
        """Generate Gantt chart as text"""
        text = "Gantt Chart:\n"
        text += "-" * 60 + "\n"
        
        # Process boxes
        for pid, start, finish in schedule:
            box_width = finish - start
            spaces_before = start * 2
            text += " " * spaces_before + "[" + str(pid).center(box_width * 2 - 2) + "]"
        text += "\n"
        
        # Time axis
        max_time = schedule[-1][2]
        for i in range(max_time + 1):
            text += str(i).ljust(2)
        text += "\n" + "-" * 60 + "\n"
        
        return text
    
    def generate_metrics_text(self, output_data):
        """Generate performance metrics as text"""
        total_waiting = 0
        total_turnaround = 0
        
        for item in output_data:
            if len(item) == 7:
                waiting = item[5]
                turnaround = item[6]
            else:
                waiting = item[6]
                turnaround = item[7]
            
            total_waiting += waiting
            total_turnaround += turnaround
        
        avg_waiting = total_waiting / len(output_data)
        avg_turnaround = total_turnaround / len(output_data)
        
        text = "Performance Metrics:\n"
        text += "-" * 40 + "\n"
        text += f"Total Processes: {len(output_data)}\n"
        text += f"Average Waiting Time: {avg_waiting:.2f}\n"
        text += f"Average Turnaround Time: {avg_turnaround:.2f}\n"
        if len(output_data[0]) == 7:
            cpu_time = output_data[-1][4]
        else:
            cpu_time = output_data[-1][5]
        text += f"Total CPU Time: {cpu_time}\n"
        text += "-" * 40 + "\n"
        
        return text
    
    def export_csv(self):
        """Export results to CSV"""
        if not self.schedule_results:
            messagebox.showwarning("Warning", "No results to export. Run simulation first.")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
            initialfile=f"scheduler_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        )
        
        if not filename:
            return
        
        try:
            with open(filename, 'w', newline='') as csvfile:
                writer = csv.writer(csvfile)
                
                for algo_name, (schedule, output_data) in self.schedule_results.items():
                    writer.writerow([algo_name])
                    
                    # Header
                    if len(output_data[0]) == 7:
                        writer.writerow(["PID", "Arrival", "Burst", "Start", "Finish", "Waiting", "Turnaround"])
                    else:
                        writer.writerow(["PID", "Arrival", "Burst", "Priority", "Start", "Finish", "Waiting", "Turnaround"])
                    
                    # Data
                    for item in output_data:
                        writer.writerow(item)
                    
                    # Metrics
                    total_waiting = 0
                    total_turnaround = 0
                    for item in output_data:
                        if len(item) == 7:
                            waiting = item[5]
                            turnaround = item[6]
                        else:
                            waiting = item[6]
                            turnaround = item[7]
                        total_waiting += waiting
                        total_turnaround += turnaround
                    
                    avg_waiting = total_waiting / len(output_data)
                    avg_turnaround = total_turnaround / len(output_data)
                    
                    writer.writerow([])
                    writer.writerow(["Metrics"])
                    writer.writerow(["Total Processes", len(output_data)])
                    writer.writerow(["Average Waiting Time", f"{avg_waiting:.2f}"])
                    writer.writerow(["Average Turnaround Time", f"{avg_turnaround:.2f}"])
                    writer.writerow([])
                    writer.writerow([])
            
            messagebox.showinfo("Success", f"Results exported to:\n{filename}")
        
        except Exception as e:
            messagebox.showerror("Error", f"Export failed: {str(e)}")


def main():
    root = tk.Tk()
    gui = CPUSchedulerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
