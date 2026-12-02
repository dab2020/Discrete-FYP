# Finding Network Motifs in an Email Network

**Course:** CS1005 - Discrete Structures, Fall 2026  
**University:** FAST-NUCES  
**Group Number (R):** 7187

## Group Members

| Name | Roll Number |
|---|---|
| Zaigham Abbas | 25i-3013 |
| Ibrahim Arif| 25i-3170 |
| Dayyan Abdullah | 25i-1004 |

## Project Overview

The purpose of this project is to identify and compare communication patterns in two departments using the SNAP email-Eu-core dataset. Each employee is represented as a vertex and each directed edge indicates that one employee sent at least one email to another employee.

The program counts the 13 connected triad classes in both departments and compares their frequencies against randomized networks with the same in-degree and out-degree for every vertex. Z-scores are used to identify motifs and anti-motifs.

## Group Parameters

R = 3013 + 3170 + 1004 = 7187

| Parameter | Value |
|---|---:|
| Group number (R) | 7187 |
| Pair index (R % 190) | 157 |
| Department positions (zero-based) | (11, 15) |
| Department A ID | 13 |
| Department B ID | 9 |
| Random networks per department (20 + R % 31) | 46 |
| Swap multiplier (5 + R % 6) | 10 |
| Swap attempts per network (A) | 2790 |
| Swap attempts per network (B) | 1460 |
| Base random seed | 7187 |

## How to Run

Python 3 and Matplotlib are required.

1. Clone or download the repository.
2. Open a terminal in the directory containing `main.py`.
3. Install Matplotlib:

   ```bash
   python -m pip install matplotlib
   ```

4. Ensure both extracted dataset text files are in the same directory as `main.py`.
5. Run the program:

   ```bash
   python main.py
   ```

The program prints the group parameters, department statistics, triad counts, degree verification results and Z-scores. It also displays the comparison chart and saves it as `motif_comparison.png`.

