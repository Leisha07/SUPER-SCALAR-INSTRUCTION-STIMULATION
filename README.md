# Superscalar Instruction Issue Simulator

**Student Name:** LEISHA SG  
**Register Number:** 26MSDFR014  
**Serial Number:** 14  
**Domain:** B – Pipelining & Advanced CPU Execution  

---

## 1. Project Introduction

Modern high-performance processors achieve instruction-level parallelism (ILP) by fetching, decoding, and issuing multiple instructions per clock cycle—a technique known as **superscalar execution**. Unlike scalar pipelines that are limited to an ideal throughput of one instruction per cycle (IPC = 1), superscalar processors can issue multiple independent instructions simultaneously to parallel execution units.

The **Superscalar Instruction Issue Simulator** is an educational Python-based computer architecture simulation project designed to model how a superscalar processor dispatches instructions, detects register data dependencies, schedules independent instructions out of order, executes them across multiple functional units with configurable latencies, and generates cycle-by-cycle execution traces.

---

## 2. Problem Statement

Understanding superscalar execution from static textbook diagrams can be challenging because students must mentally track:
- Which instructions are ready to issue in each clock cycle.
- How **Read-After-Write (RAW)**, **Write-After-Read (WAR)**, and **Write-After-Write (WAW)** data hazards constrain instruction scheduling.
- Why increasing the issue width (e.g., from 1-way to 4-way) does not always yield linear speedup when workloads contain dependency chains or limited execution resources.
- How out-of-order issue improves utilization compared to strict in-order issue when independent instructions exist behind stalled ones.

There is a need for a transparent, modular, and interactive educational simulator that separates core simulation logic from visualization, enforces accurate dependency checking, and produces verifiable cycle-by-cycle execution traces.

---

## 3. Objectives

- Build an actual working cycle-accurate educational superscalar processor simulator in Python.
- Model **in-order instruction dispatch** into an instruction issue queue.
- Support **out-of-order issue** of independent instructions up to a configurable **issue width (1 to 4)**.
- Implement explicit detection and differentiated handling of **RAW**, **WAR**, and **WAW** register dependencies.
- Model **multiple execution units** with **configurable instruction execution latencies**.
- Track instruction lifecycle states from dispatch through issue, execution, and completion.
- Generate detailed **cycle-by-cycle execution traces** along with **IPC (Instructions Per Cycle)** and **stall analysis** metrics.
- Provide an interactive **Streamlit** dashboard with **Pandas** tables and **Plotly** visualizations backed by **Pytest** automated verification.

---

## 4. Scope

### In Scope
- Parsing assembly-like instruction workloads (`ADD`, `SUB`, `MUL`, `DIV`, `LOAD`, `STORE`, etc.).
- Configurable superscalar issue width (1, 2, 3, or 4 instructions per cycle).
- Configurable instruction latencies and execution unit counts.
- Explicit RAW, WAR, and WAW hazard detection without register renaming.
- Cycle-by-cycle trace logging, IPC calculation, and stall breakdown.
- Automated unit and integration tests using `pytest`.
- Interactive visualization frontend using `streamlit`, `pandas`, and `plotly`.

### Out of Scope (Initial Version)
- **Register renaming** (WAR and WAW hazards are handled directly on architectural registers).
- **Speculative execution** and branch prediction (focus is on straight-line/data-dependency-driven instruction issue).
- Cache hierarchy, virtual memory, or cycle-accurate DRAM timing.

---

## 5. Technology Stack

| Component | Technology |
| :--- | :--- |
| Core Simulation Engine | Python 3 |
| Interactive Frontend | Streamlit |
| Tabular Trace & Metrics | Pandas |
| Charts & Timeline Visualizations | Plotly |
| Automated Testing | Pytest |

---

## 6. Proposed Features

1. **Workload Loader & Decoder:** Parses structured instruction files (`independent.txt`, `dependent.txt`, `mixed.txt`, `sample_workload.txt`) or custom user input into internal instruction objects.
2. **Configurable Processor Parameters:** Adjust issue width (1–4), execution unit availability, and per-opcode execution latencies.
3. **Dependency Analyzer:** Identifies RAW, WAR, and WAW hazards among in-flight and queued instructions with hazard-specific waiting rules.
4. **Out-of-Order Issue Scheduler:** Scans the issue queue each cycle to issue up to $N$ ready, hazard-free instructions when execution units are available.
5. **Cycle-by-Cycle Execution Trace:** Records instruction state transitions (`DISPATCHED`, `WAITING`, `ISSUED`, `EXECUTING`, `COMPLETED`) per clock cycle.
6. **Performance & Stall Analytics:** Computes total cycles, IPC, issue-slot utilization, and stall causes (data hazard vs. structural hazard).

---

## 7. Proposed System Architecture

The project strictly separates the simulation backend (`simulator/`) from the presentation layer (`app.py`):

- **`simulator/instruction.py`**: Defines instruction attributes, operands, latencies, and lifecycle states.
- **`simulator/instruction_decoder.py`**: Parses textual instructions into validated `Instruction` instances.
- **`simulator/issue_queue.py`**: Maintains dispatched instructions waiting to be issued.
- **`simulator/dependency_checker.py`**: Evaluates RAW, WAR, and WAW hazards against older queued and executing instructions.
- **`simulator/scheduler.py`**: Selects up to `issue_width` ready instructions per cycle.
- **`simulator/execution_unit.py`**: Models functional units, remaining execution cycles, and instruction completion.
- **`simulator/processor.py`**: Orchestrates the cycle-by-cycle simulation loop and produces the execution trace and summary metrics.
- **`app.py`**: Streamlit UI consuming outputs from `simulator/` for interactive exploration.

For detailed component interactions and data flow, see [docs/architecture.md](docs/architecture.md).  
For scheduling and dependency-handling rules, see [docs/algorithm.md](docs/algorithm.md).

---

## 8. Expected Outcomes

- A clean, modular, and well-tested superscalar processor simulator suitable for undergraduate Computer Architecture coursework and demonstration.
- Clear empirical demonstration of how data dependencies (RAW, WAR, WAW) and issue width (1–4) affect IPC and pipeline stalls across independent, dependent, and mixed workloads.
- Reproducible, test-verified cycle-by-cycle execution traces and visual timelines that make superscalar instruction scheduling easy to inspect and understand.

