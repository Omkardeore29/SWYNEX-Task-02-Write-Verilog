SWYNEX VLSI Design Internship

Task 02 – Write Verilog

1. Project Overview

This project implements a small synthesizable digital controller using Verilog HDL.

The controller uses reset, enable, input_a and input_b signals to generate output_y.

2. Objective

Implement digital controller logic using Verilog.

Verify the design using a Verilog testbench.

Validate all 16 supplied practice records.

Test missing and invalid input conditions.

3. Tools Used

Verilog HDL

EDA Playground

Icarus Verilog (online simulator)

Python 3

Visual Studio Code / Notepad

4. Input Data

The supplied practice-data.csv contains 16 synthetic practice records.

Fields:

case_id

reset

enable

input_a

input_b

expected_output

5. Logic Implementation

The controller follows the Boolean expression:

Y = (~reset) & enable & input_a & input_b

The output is HIGH only when reset = 0, enable = 1, input_a = 1 and input_b = 1.

6. Implementation Workflow

Reviewed the supplied CSV files.

Created the Verilog source file.

Created the Verilog testbench.

Simulated all 16 input combinations using EDA Playground.

Created a Python validation script.

Validated normal, missing and invalid input cases.

Recorded the validation results.

7. Validation Results

Test

Result

Verilog simulation

16/16 PASS

Practice-data validation

16/16 PASS

Missing-input test

PASS

Constraint-violation test

PASS

8. Assumptions and Limitations

All supplied data is synthetic practice data.

Inputs must be binary values (0 or 1).

The Verilog module implements combinational logic.

Missing and invalid CSV inputs are rejected by the Python validation script.

The design has been simulated but not physically implemented on FPGA hardware.

9. Deliverables

Verilog source code

Verilog testbench

Python validation script

Validation results CSV

Python validation output log

Simulation evidence screenshot

10. Conclusion

The digital controller was successfully implemented using Verilog HDL. All 16 simulation combinations passed, and the Python validation checks successfully rejected missing and invalid inputs.
