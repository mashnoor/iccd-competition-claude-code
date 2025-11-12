# Example Prompts for Claude CLI

Quick reference of effective prompts for RTL optimization.

## Basic Optimization

### Minimal Prompt (Recommended First Try)

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

Optimize @prob_1/prob_1.v

Apply safe optimizations following competition rules.
Output ONLY Verilog code to prob_1/prob_1_optimized.v
```

### Standard Prompt

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

Optimize @prob_1/prob_1.v

Apply these safe optimizations:
- Common Subexpression Elimination (CSE)
- Dead code elimination
- Constant folding and propagation
- Boolean simplification
- Strength reduction (power-of-2 optimizations)
- MUX optimizations
- Datapath width optimization

Competition rules:
- Preserve exact module name and all I/O ports
- Maintain functional equivalence
- Use only synthesizable constructs

Output format:
- Return ONLY the Verilog code
- No markdown fences (no ```)
- No explanatory text
- Save to prob_1/prob_1_optimized.v
```

## Analysis Before Optimization

### Request Analysis First

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md
@optimizer-agent-simple-claude/OPTIMIZATION_CHECKLIST.md

Please analyze @prob_1/prob_1.v and provide:

1. Module interface (name, ports, widths)
2. Detected patterns (repeated expressions, unused signals, optimization opportunities)
3. Recommended optimizations with estimated impact (high/medium/low)
4. Risk assessment for each optimization
5. Suggested optimization priority

Do not generate optimized code yet - analysis only.
```

### Then Optimize Based on Analysis

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

Based on the analysis above, apply the recommended optimizations to @prob_1/prob_1.v

Focus on [high-impact optimizations from analysis].

Preserve interface. Output ONLY Verilog code to prob_1/prob_1_optimized.v
```

## Targeted Optimization

### Area-Focused

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

Current PPA shows area bottleneck.

Optimize @prob_1/prob_1_optimized.v for AREA reduction:
- Aggressive Common Subexpression Elimination (CSE)
- Resource sharing across time
- Dead code elimination
- Register and datapath width optimization
- Register merging
- Logic minimization

Preserve interface and functionality.
Output ONLY Verilog code to prob_1/prob_1_area_opt.v
```

### Performance-Focused

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

Current PPA from @prob_1/ppa.txt shows critical path of 8.5 ns.

Optimize @prob_1/prob_1_optimized.v for PERFORMANCE:
- Identify and reduce critical paths
- Apply logic factoring
- Break long combinational chains
- Consider pipelining IF latency acceptable
- Parallel computation extraction

Preserve interface. Do not significantly increase area.
Output ONLY Verilog code to prob_1/prob_1_perf_opt.v
```

### Power-Focused

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

Current PPA shows high power consumption.

Optimize @prob_1/prob_1_optimized.v for POWER reduction:
- Clock gating (where safe)
- Operand isolation
- Glitch reduction
- Gray encoding for counters/FSMs
- Reduce switching activity

Preserve interface and functionality.
Output ONLY Verilog code to prob_1/prob_1_power_opt.v
```

## With PPA Feedback

### Iteration 2+ with Metrics

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

Previous optimization results from @prob_1/ppa.txt:
- Area: 1234 units (target: <1000)
- Performance: 5.2 ns (acceptable)
- Power: 45 mW (acceptable)

Optimize @prob_1/prob_1_optimized.v focusing on AREA:
- CSE for arithmetic operations
- Resource sharing for adders/multipliers
- Width optimization for registers
- Logic minimization

Maintain or improve performance and power.
Preserve interface.
Output ONLY Verilog code to prob_1/prob_1_iter2.v
```

### Balanced Multi-Objective

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

Current PPA from @prob_1/ppa.txt shows:
- Area: good
- Performance: needs 15% improvement
- Power: needs 20% reduction

Apply balanced optimization to @prob_1/prob_1_optimized.v:
- Primary: Reduce critical path (light pipelining if needed)
- Secondary: Add selective clock gating for power
- Maintain: Area (do not significantly increase)

Preserve interface.
Output ONLY Verilog code to prob_1/prob_1_balanced.v
```

## Domain-Specific

### Datapath-Heavy Design

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

The design @prob_1/prob_1.v is datapath-heavy with arithmetic operations.

Apply datapath-specific optimizations:
- Common Subexpression Elimination for arithmetic
- Strength reduction (replace * and / by powers of 2)
- Operator sharing (share adders, multipliers)
- Boolean simplification
- Bit-width optimization

Preserve interface.
Output ONLY Verilog code to prob_1/prob_1_datapath_opt.v
```

### FSM-Heavy Design

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

The design @prob_1/prob_1.v contains finite state machine(s).

Apply FSM-specific optimizations:
- State minimization (merge redundant states)
- Optimize state encoding if beneficial
- Simplify transition logic
- Optimize output logic

Preserve exact functionality and interface.
Output ONLY Verilog code to prob_1/prob_1_fsm_opt.v
```

### Memory/Register-Heavy Design

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

The design @prob_1/prob_1.v uses significant memory/registers.

Apply memory-specific optimizations:
- Register packing (group signals into vectors)
- Right-size FIFO depths
- Memory sharing if applicable
- Clock gating for idle memory blocks

Preserve interface.
Output ONLY Verilog code to prob_1/prob_1_memory_opt.v
```

### MUX-Heavy Design

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

The design @prob_1/prob_1.v contains many multiplexers.

Apply MUX-specific optimizations:
- Eliminate identity MUXes
- Factor out common MUX inputs
- Decompose large MUXes into balanced trees
- One-hot MUX to OR-reduction
- MUX width optimization
- Partial MUXing

Preserve interface.
Output ONLY Verilog code to prob_1/prob_1_mux_opt.v
```

## Incremental Optimization

### Step 1: Safe Only

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

Apply ONLY safe, conservative optimizations to @prob_1/prob_1.v:
- Dead code elimination
- Constant folding
- Boolean simplification

No structural changes. No risk.
Output ONLY Verilog code to prob_1/prob_1_step1.v
```

### Step 2: Add CSE and Strength Reduction

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

Continue optimizing @prob_1/prob_1_step1.v:
- Common Subexpression Elimination (CSE)
- Strength reduction (power-of-2 operations)

Preserve interface.
Output ONLY Verilog code to prob_1/prob_1_step2.v
```

### Step 3: Add MUX and Width Optimizations

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

Continue optimizing @prob_1/prob_1_step2.v:
- MUX optimizations
- Datapath width optimization

Preserve interface.
Output ONLY Verilog code to prob_1/prob_1_step3.v
```

## Conservative vs Aggressive

### Conservative (Low Risk)

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

Apply ONLY low-risk optimizations to @prob_1/prob_1.v:
- Dead code elimination
- Constant folding
- Boolean simplification
- Strength reduction

Do NOT:
- Change structure
- Add pipelining
- Modify FSM encoding
- Change memory organization

Preserve interface.
Output ONLY Verilog code to prob_1/prob_1_conservative.v
```

### Aggressive (High Impact)

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

Apply aggressive optimizations to @prob_1/prob_1.v for maximum PPA improvement:
- Extensive CSE
- Resource sharing
- Operator reuse
- FSM optimization
- Clock gating
- Pipelining (if beneficial)

Balance area/performance/power for best overall score.
Preserve interface and functionality.
Output ONLY Verilog code to prob_1/prob_1_aggressive.v
```

## Troubleshooting Prompts

### If Output Has Markdown Fences

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

Optimize @prob_1/prob_1.v

IMPORTANT OUTPUT FORMAT:
Return the raw Verilog code ONLY.
Do NOT wrap in markdown code fences (no ```).
Do NOT include any explanatory text.
Just the module code itself, starting with "module" and ending with "endmodule".

Save to prob_1/prob_1_optimized.v
```

### If Interface Was Changed

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

Optimize @prob_1/prob_1.v

CRITICAL REQUIREMENTS:
- Module name must remain exactly: [module_name]
- ALL ports must be preserved EXACTLY:
  * [list all ports with directions and widths]
- Do NOT add any new ports
- Do NOT remove any ports
- Do NOT rename any ports
- Do NOT change port widths

Internal logic may be optimized, but interface is FIXED.
Output ONLY Verilog code to prob_1/prob_1_optimized.v
```

### If Code Has Synthesis Errors

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

Optimize @prob_1/prob_1.v

Requirements:
- Use ONLY synthesizable Verilog/SystemVerilog
- No $display, $monitor, or system tasks
- No #delay or timing constructs
- No initial blocks for synthesis
- All case statements must have default
- No latches (use explicit else in combinational logic)
- All outputs must be assigned in all paths

Output ONLY Verilog code to prob_1/prob_1_optimized.v
```

## Template for Custom Prompt

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

[Optional: Include PPA feedback]
Current metrics from @prob_X/ppa.txt: [metrics]

Optimize @prob_X/prob_X.v

Focus areas:
- [Primary optimization goal: area/performance/power]
- [Specific techniques to apply]

Constraints:
- Preserve exact module name: [name]
- Preserve all I/O ports
- [Any other constraints]

Output format:
- Return ONLY Verilog code
- No markdown fences
- No explanations
- Save to prob_X/prob_X_[version].v
```

## Quick Copy-Paste Commands

### Basic (Most Common)

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md
Optimize @prob_1/prob_1.v
Apply safe optimizations. Preserve interface. Output ONLY Verilog to prob_1/prob_1_optimized.v
```

### With Analysis

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md
Analyze @prob_1/prob_1.v for optimization opportunities, then apply safe optimizations.
Preserve interface. Output ONLY Verilog to prob_1/prob_1_optimized.v
```

### Area Focus

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md
Optimize @prob_1/prob_1.v for AREA: CSE, resource sharing, width optimization.
Preserve interface. Output ONLY Verilog to prob_1/prob_1_area.v
```

### Performance Focus

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md
Optimize @prob_1/prob_1.v for PERFORMANCE: critical path reduction, logic factoring.
Preserve interface. Output ONLY Verilog to prob_1/prob_1_perf.v
```

### Power Focus

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md
Optimize @prob_1/prob_1.v for POWER: clock gating, operand isolation, glitch reduction.
Preserve interface. Output ONLY Verilog to prob_1/prob_1_power.v
```
