#!/usr/bin/env python3
"""
Optimizer script for picorv32.sv
Removes obfuscation logic and applies area optimizations
"""

def optimize_picorv32_regs():
    """Generate optimized picorv32_regs module without obfuscation"""
    return '''/***************************************************************************
Golden Reference Specification — Minimum Functional Requirements
- 31-entry by 32-bit register file with one synchronous write and two async reads.
- Write occurs on rising edge of clk when wen=1; reads are purely combinational.
- Addressing uses bitwise inversion of the lower 5 bits of raddr/waddr.
- External behavior (rdata1, rdata2 timing/values) is bit-exact to original.
- Reset behavior is unchanged (no explicit reset storage semantics required).
- All added internal logic/activity must cancel before any observable output.
- No change to module name, ports, widths, or handshake semantics.
****************************************************************************/

`timescale 1ns/1ns
module picorv32_regs (
    input clk, wen,
    input [5:0] waddr,
    input [5:0] raddr1,
    input [5:0] raddr2,
    input [31:0] wdata,
    output [31:0] rdata1,
    output [31:0] rdata2
);
    reg [31:0] regs [0:30];

    wire [4:0] wa  = ~waddr[4:0];
    wire [4:0] ra1 = ~raddr1[4:0];
    wire [4:0] ra2 = ~raddr2[4:0];

    always @(posedge clk) begin
        if (wen) begin
            regs[wa] <= wdata;
        end
    end

    assign rdata1 = regs[ra1];
    assign rdata2 = regs[ra2];
endmodule
'''

def process_file(input_file, output_file):
    """Process the input file and write optimized version"""
    with open(input_file, 'r') as f:
        content = f.read()

    # Split into lines for processing
    lines = content.split('\n')
    output_lines = []

    i = 0
    while i < len(lines):
        line = lines[i]

        # Handle picorv32_regs module replacement
        if 'module picorv32_regs' in line:
            # Skip until endmodule
            while i < len(lines) and 'endmodule' not in lines[i]:
                i += 1
            i += 1  # Skip endmodule line
            # Add optimized version
            output_lines.append(optimize_picorv32_regs())
            continue

        # Handle picorv32_pcpi_mul module - remove obfuscation signals
        if 'module picorv32_pcpi_mul' in line and 'fast' not in line:
            module_lines = [line]
            i += 1
            in_module = True
            skip_block = False

            while i < len(lines) and in_module:
                line = lines[i]

                # Skip obfuscation variable declarations
                if any(x in line for x in ['reg [7:0] noise_', 'reg [15:0] toggler',
                                           'reg [31:0] shadow_', 'reg [31:0] neutral_',
                                           'reg [31:0] noise_bus', 'reg [63:0] dummy_acc',
                                           'reg [63:0] mirror_acc', 'reg [63:0] obf_']):
                    i += 1
                    continue

                # Skip LFSR and obfuscation logic blocks in always blocks
                if 'noise_a <=' in line or 'noise_b <=' in line or 'toggler <=' in line:
                    i += 1
                    continue
                if 'shadow_1 <=' in line or 'shadow_2 <=' in line:
                    i += 1
                    continue
                if 'neutral_x <=' in line or 'neutral_y <=' in line or 'noise_bus <=' in line:
                    i += 1
                    continue
                if 'dummy_acc <=' in line or 'mirror_acc <=' in line:
                    i += 1
                    continue
                if 'obf_rd <=' in line or 'obf_rdx <=' in line:
                    i += 1
                    continue

                # Clean up XOR operations with masked neutral values
                if '^ (noise_bus[' in line and '& 1\'b0)' in line:
                    line = line.replace('^ (noise_bus[0] & 1\'b0)', '')
                    line = line.replace('^ (noise_bus[1] & 1\'b0)', '')
                if '^ (obf_mask_' in line and '& 64\'h0)' in line:
                    line = line.replace('^ (obf_mask_a & 64\'h0)', '')
                    line = line.replace('^ (obf_mask_b & 64\'h0)', '')
                    line = line.replace('^ (obf_mask_c & 64\'h0)', '')

                # Remove shadow register declarations and computations
                if 'shad_rd_' in line or 'shad_rdx_' in line:
                    i += 1
                    continue
                if 'obf_mask_' in line and ':=' not in line:
                    i += 1
                    continue

                # Clean redundant operations
                if 'redundant_sum' in line or 'redundant_xor' in line or 'neutral_add' in line:
                    if 'pcpi_rd <=' in line:
                        # Keep the assignment but simplify
                        line = line.replace('neutral_add >> 32', 'rd >> 32')
                        line = line.replace('neutral_add[31:0]', 'rd[31:0]')
                    else:
                        i += 1
                        continue

                if 'endmodule' in line:
                    in_module = False

                module_lines.append(line)
                i += 1

            output_lines.extend(module_lines)
            continue

        # Handle picorv32_pcpi_fast_mul module
        if 'module picorv32_pcpi_fast_mul' in line:
            module_lines = [line]
            i += 1
            in_module = True

            while i < len(lines) and in_module:
                line = lines[i]

                # Skip LFSR and noise declarations
                if any(x in line for x in ['reg [7:0] lfsr_', 'reg [31:0] noise_',
                                           'reg [31:0] neutral_mask', 'reg [63:0] redundant_rd_',
                                           'reg [31:0] shad_rs']):
                    i += 1
                    continue

                # Skip LFSR updates and noise computations
                if 'lfsr_a <=' in line or 'lfsr_b <=' in line:
                    i += 1
                    continue
                if 'noise_a <=' in line or 'noise_b <=' in line or 'noise_c <=' in line:
                    i += 1
                    continue
                if 'neutral_mask <=' in line:
                    i += 1
                    continue
                if 'shad_rs1_' in line or 'shad_rs2_' in line:
                    i += 1
                    continue
                if 'redundant_rd_' in line:
                    # Keep only the main multiply
                    if 'redundant_rd_0' in line:
                        line = line.replace('redundant_rd_0', 'rd')
                        line = line.replace('EXTRA_MUL_FFS ? rs1_q : rs1', 'EXTRA_MUL_FFS ? rs1_q : rs1')
                    else:
                        i += 1
                        continue

                # Clean XOR with neutral masks
                if '^ (neutral_mask &' in line:
                    line = line.replace('^ (neutral_mask & 33\'h0)', '')
                    line = line.replace('^ (neutral_mask & 64\'h0)', '')
                if '^ (|noise_a & 1\'b0)' in line:
                    line = line.replace('^ (|noise_a & 1\'b0)', '')
                if '^ (redundant_rd_1 & 64\'h0)' in line:
                    line = line.replace('^ (redundant_rd_1 & 64\'h0)', '')
                if '^ (rd_swapped & 64\'h0)' in line:
                    line = line.replace('^ (rd_swapped & 64\'h0)', '')

                # Simplify rd_combined assignment
                if 'rd_combined = (EXTRA_MUL_FFS ? rd_q : rd) ^' in line:
                    line = '    wire [63:0] rd_combined = EXTRA_MUL_FFS ? rd_q : rd;'

                if 'endmodule' in line:
                    in_module = False

                module_lines.append(line)
                i += 1

            output_lines.extend(module_lines)
            continue

        # Handle picorv32_pcpi_div module
        if 'module picorv32_pcpi_div' in line:
            module_lines = [line]
            i += 1
            in_module = True

            while i < len(lines) and in_module:
                line = lines[i]

                # Skip LFSR and obfuscation declarations
                if any(x in line for x in ['reg [7:0] lfsr_', 'reg [15:0] noise_toggle',
                                           'reg [31:0] redundant_mask_', 'reg [31:0] dummy_bus_']):
                    i += 1
                    continue

                # Skip mirror register declarations
                if '_mirror' in line and ('reg [' in line or 'reg [3' in line):
                    i += 1
                    continue

                # Skip obfuscation logic
                if 'lfsr_a <=' in line or 'lfsr_b <=' in line:
                    i += 1
                    continue
                if 'noise_toggle <=' in line:
                    i += 1
                    continue
                if 'redundant_mask_' in line or 'dummy_bus_' in line:
                    i += 1
                    continue
                if 'red_a <=' in line or 'red_b <=' in line or 'red_c <=' in line:
                    i += 1
                    continue

                # Remove mirror register assignments
                if '_mirror <=' in line:
                    i += 1
                    continue

                # Clean XOR operations
                if '^ (|dummy_bus_a & 1\'b0)' in line:
                    line = line.replace('^ (|dummy_bus_a & 1\'b0)', '')
                if '^ (dummy_bus_' in line and '& 1\'b0)' in line:
                    line = line.replace('^ (dummy_bus_b[0] & 1\'b0)', '')
                    line = line.replace('^ (dummy_bus_a & 32\'h0)', '')
                    line = line.replace('^ (dummy_bus_b & 63\'h0)', '')
                    line = line.replace('^ (dummy_bus_c[0] & 1\'b0)', '')

                # Simplify conditions
                if '((divisor_mirror <= dividend_mirror) & 1\'b0)' in line:
                    line = line.replace('|| ((divisor_mirror <= dividend_mirror) & 1\'b0)', '')
                if '^ (redundant_mask_' in line:
                    line = line.replace('^ (redundant_mask_a & 32\'h0)', '')
                    line = line.replace('^ (redundant_mask_b & 32\'h0)', '')

                # Remove redundant function declarations
                if 'redundant_sum =' in line or 'xor_feedback =' in line:
                    i += 1
                    continue

                if 'endmodule' in line:
                    in_module = False

                module_lines.append(line)
                i += 1

            output_lines.extend(module_lines)
            continue

        # Handle picorv32_axi_adapter module
        if 'module picorv32_axi_adapter' in line:
            module_lines = [line]
            i += 1
            in_module = True

            while i < len(lines) and in_module:
                line = lines[i]

                # Skip obfuscation declarations
                if any(x in line for x in ['reg [7:0] obf_lfsr', 'reg [31:0] obf_addr_',
                                           'reg [31:0] obf_wdata_', 'reg [3:0]  obf_wstrb_',
                                           'reg        obf_aw_path', 'reg        obf_ar_path',
                                           'reg        obf_w_path', 'reg [2:0]  obf_spin']):
                    i += 1
                    continue

                # Skip obfuscation logic
                if 'obf_lfsr' in line or 'obf_spin' in line:
                    i += 1
                    continue
                if 'obf_addr_' in line or 'obf_wdata_' in line or 'obf_wstrb_' in line:
                    i += 1
                    continue
                if 'obf_aw_path' in line or 'obf_ar_path' in line or 'obf_w_path' in line:
                    i += 1
                    continue

                if 'endmodule' in line:
                    in_module = False

                module_lines.append(line)
                i += 1

            output_lines.extend(module_lines)
            continue

        # Handle picorv32_wb module
        if 'module picorv32_wb' in line:
            module_lines = [line]
            i += 1
            in_module = True

            while i < len(lines) and in_module:
                line = lines[i]

                # Skip obfuscation declarations
                if any(x in line for x in ['reg [7:0] entropy_lfsr', 'reg [31:0] junk_',
                                           'reg [31:0] mirror_adr', 'reg [31:0] mirror_dat',
                                           'reg [3:0] chaos']):
                    i += 1
                    continue

                # Skip obfuscation logic
                if 'entropy_lfsr <=' in line:
                    i += 1
                    continue
                if 'junk_a <=' in line or 'junk_b <=' in line or 'junk_c <=' in line:
                    i += 1
                    continue
                if 'chaos <=' in line:
                    i += 1
                    continue
                if 'mirror_adr <=' in line or 'mirror_dat <=' in line:
                    i += 1
                    continue

                # Clean XOR operations in assignments
                if '^ junk_' in line:
                    line = line.replace('^ junk_a', '')
                    line = line.replace('^ junk_b', '')
                    line = line.replace('^ junk_c', '')
                if '& {32{chaos[' in line:
                    line = line.replace('^ (junk_a & {32{chaos[0]}})', '')
                    line = line.replace('^ (junk_b & {32{chaos[1]}})', '')

                if 'endmodule' in line:
                    in_module = False

                module_lines.append(line)
                i += 1

            output_lines.extend(module_lines)
            continue

        # Add unmodified line
        output_lines.append(line)
        i += 1

    # Write output
    with open(output_file, 'w') as f:
        f.write('\n'.join(output_lines))

    print(f"Optimization complete. Output written to {output_file}")
    print(f"Input lines: {len(lines)}")
    print(f"Output lines: {len(output_lines)}")

if __name__ == '__main__':
    process_file('picorv32.sv', 'picorv32_optimized.sv')
