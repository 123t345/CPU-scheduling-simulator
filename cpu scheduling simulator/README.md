# CPU Scheduling Simulator

A comprehensive educational tool that simulates and visualizes CPU scheduling algorithms with both CLI and GUI interfaces.

## Overview

This project implements four major CPU scheduling algorithms used in operating systems:
- **FCFS** (First-Come-First-Served)
- **SJF** (Shortest Job First)
- **Round Robin**
- **Priority Scheduling**

## Features

### 🎯 Core Features
- ✅ Multiple scheduling algorithms
- ✅ Real-time Gantt chart visualization
- ✅ Performance metrics calculation
- ✅ Interactive GUI and CLI interfaces
- ✅ Process priority support
- ✅ Export results to CSV
- ✅ Custom time quantum for Round Robin

### 📊 Visualizations
- ASCII Gantt charts showing process execution timeline
- Performance metrics (waiting time, turnaround time, CPU time)
- Side-by-side algorithm comparison
- Color-coded process display

### 💾 Export Features
- Save simulation results to CSV format
- Timestamped file naming
- Complete metrics export

## Installation

### Requirements
- Python 3.6+
- tkinter (usually comes with Python)
- No external dependencies required

### Setup
```bash
# Clone or download the repository
cd cpu\ scheduling\ simulator

# Run the GUI
python gui.py

# Or run the CLI version
python main.py
```

## Usage

### GUI Mode (Recommended)

1. **Run the application:**
   ```bash
   python gui.py
   ```

2. **Add Processes:**
   - Enter PID, Arrival Time, Burst Time (and Priority for priority scheduling)
   - Click "Add Process"
   - Or load an example: "Small (3 processes)" or "Large (4 processes)"

3. **Select Algorithms:**
   - Check the algorithms you want to run
   - Set Round Robin Time Quantum (default: 2)

4. **Run Simulation:**
   - Click "Run Simulation"
   - View results in tabbed interface

5. **Export Results:**
   - Click "Export Results to CSV"
   - Choose save location

### CLI Mode

1. **Interactive Mode:**
   ```bash
   python main.py
   ```
   - Select option 1 for example processes
   - Select option 2 for custom processes
   - Select option 3 for priority scheduling

2. **Demo Scripts:**
   ```bash
   python demo.py              # Standard algorithms demo
   python priority_demo.py     # Priority scheduling demo
   ```

## Process Input Format

### Standard Algorithms (FCFS, SJF, Round Robin)
```
PID Arrival_Time Burst_Time
Example: 1 0 5
```

### Priority Scheduling
```
PID Arrival_Time Burst_Time Priority
Example: 1 0 5 2
Note: Lower priority number = Higher priority
```

## Algorithm Descriptions

### FCFS (First-Come-First-Served)
- Simplest scheduling algorithm
- Processes execute in the order they arrive
- Non-preemptive
- Can suffer from convoy effect

### SJF (Shortest Job First)
- Selects process with shortest burst time
- Optimal for minimizing average waiting time
- Non-preemptive
- Starvation possible for long processes

### Round Robin
- Each process gets a time quantum
- After quantum expires, process goes to back of queue
- Preemptive
- Fair distribution of CPU time
- Time quantum affects performance

### Priority Scheduling
- Processes with higher priority (lower number) execute first
- Supports different priority levels
- Non-preemptive
- Can prevent starvation if properly configured

## Performance Metrics

- **Waiting Time**: Total time process waits in ready queue
- **Turnaround Time**: Total time from arrival to completion
- **CPU Time**: Total time CPU is busy
- **Average Waiting Time**: Mean waiting time of all processes
- **Average Turnaround Time**: Mean turnaround time of all processes

## Project Structure

```
cpu scheduling simulator/
├── main.py                 # CLI entry point
├── gui.py                  # GUI entry point (NEW)
├── algorithms/
│   ├── __init__.py
│   ├── fcfs.py            # FCFS algorithm
│   ├── sjf.py             # SJF algorithm
│   ├── rr.py              # Round Robin algorithm
│   └── priority.py        # Priority scheduling
├── utils.py               # Utility functions
├── demo.py                # CLI demo
├── priority_demo.py       # Priority demo
└── README.md              # This file
```

## Code Style

The project follows these conventions:
- ✅ No lambda functions
- ✅ No list/dict comprehensions
- ✅ No map/filter/reduce functions
- ✅ Explicit loops instead of shortcuts
- ✅ Clear, readable code

## Example Usage

### CLI Example
```bash
$ python main.py
==================================================
CPU Scheduling Simulator
==================================================
1. Use example processes (standard algorithms)
2. Enter custom processes (standard algorithms)
3. Enter custom processes with PRIORITY SCHEDULING
4. Exit
==================================================
Select option (1-4): 1

Using example processes...

============================================================
FCFS Scheduling:
============================================================
Process 1: Start = 0, Finish = 5
Process 2: Start = 5, Finish = 8
Process 3: Start = 8, Finish = 16
Process 4: Start = 16, Finish = 22

Gantt Chart:
------------------------------------------------------------
[   1    ]          [ 2  ]                [      3       ]
...
```

### GUI Example
1. Launch `python gui.py`
2. Load example: "Large (4 processes)"
3. Select: FCFS, SJF, Round Robin
4. Click "Run Simulation"
5. View results in tabs
6. Export to CSV

## Tips & Tricks

- **Comparing algorithms**: Use the GUI to easily compare all algorithms side-by-side
- **Testing edge cases**: CLI mode is good for testing specific process configurations
- **Priority levels**: Use 1 for highest, 2 for medium, 3 for lowest priority
- **RR optimization**: Adjust time quantum to see how it affects performance
- **Bulk analysis**: Export results for further analysis in spreadsheet software

## Educational Use Cases

- Learning OS scheduling concepts
- Understanding algorithm trade-offs
- Student projects and assignments
- Teaching performance metrics
- Demonstrating scheduling impact on system performance

## Performance Characteristics

| Algorithm | Average WT | Average TT | Preemptive | Starvation |
|-----------|-----------|-----------|-----------|-----------|
| FCFS | Varies | Varies | No | No |
| SJF | Low | Low | No | Yes |
| Round Robin | Medium | High | Yes | No |
| Priority | Low | Medium | No | Yes* |

*Starvation possible without aging mechanism

## Future Enhancements

- [ ] Preemptive SJF
- [ ] Preemptive Priority with aging
- [ ] I/O operation simulation
- [ ] Real-time process support
- [ ] Multi-level queue scheduling
- [ ] Graphical Gantt chart (matplotlib)
- [ ] Process starvation prevention

## Troubleshooting

### GUI won't open
- Ensure tkinter is installed: `python -m tkinter`
- On Linux: `sudo apt-get install python3-tk`

### Import errors
- Verify all algorithm files exist in `algorithms/` folder
- Check `__init__.py` exists in `algorithms/`

### Simulation errors
- Ensure all processes have valid numeric values
- Check for duplicate PIDs
- Verify priority values when using priority scheduling

## License

Educational project - Free to use and modify

## Contributing

Feel free to:
- Report bugs
- Suggest enhancements
- Submit code improvements
- Share use cases

## Contact & Support

For questions or issues, please refer to the code comments or documentation.

---

**Version 2.0** - GUI Enhanced
Last Updated: March 2026
