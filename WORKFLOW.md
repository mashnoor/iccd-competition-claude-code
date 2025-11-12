# Claude CLI Workflow for RTL Optimization

## Setup

### Prerequisites
1. Claude CLI installed and authenticated
2. Problem folder structure:
   ```
   prob_1/
   ├── prob_1.v          # Original RTL design
   └── ppa.txt           # (Optional) PPA metrics from previous submission
   ```

### Context Setup
The `OPTIMIZATION_CONTEXT.md` file contains all optimization techniques and rules. Reference it when asking Claude to optimize.

## Basic Workflow

### Step 1: Initial Optimization

Navigate to your project directory and run:

```bash
cd /Users/mashnoor/personal_works/iccd-rtl-optimizer
```

Then ask Claude to optimize with context:

```bash
claude code
```

In Claude CLI, type:

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

Please optimize the RTL code in @prob_1/prob_1.v

Follow all competition rules:
1. Preserve module name and all I/O ports exactly
2. Maintain functional equivalence
3. Output only synthesizable code
4. Return ONLY the optimized Verilog code (no explanations, no markdown fences)

Apply safe optimizations:
- Common Subexpression Elimination (CSE)
- Dead code elimination
- Constant folding and propagation
- Boolean simplification
- Strength reduction (replace multiplications/divisions by powers of 2)
- MUX optimizations
- Register/signal width optimization

Save the output to prob_1/prob_1_optimized.v
```

### Step 2: Review and Submit

1. **Review Generated Code**:
   ```bash
   cat prob_1/prob_1_optimized.v
   ```

2. **Verify Interface Unchanged**:
   ```bash
   # Compare module signatures
   grep -A 20 "^module" prob_1/prob_1.v
   grep -A 20 "^module" prob_1/prob_1_optimized.v
   ```

3. **Submit to Competition Platform**:
   - Upload `prob_1_optimized.v` (rename to `prob_1.v` for submission)
   - Wait for PPA results

### Step 3: Iterative Optimization with PPA Feedback

After getting PPA results from the platform:

1. **Save PPA Results**:
   ```bash
   # Copy PPA results to prob_1/ppa.txt
   echo "Area: 1234 units
   Performance: 5.2 ns
   Power: 23.4 mW" > prob_1/ppa.txt
   ```

2. **Ask Claude for Targeted Optimization**:

   ```
   @optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

   Please optimize the RTL code in @prob_1/prob_1_optimized.v

   Current PPA metrics from @prob_1/ppa.txt show:
   - Area: [X units]
   - Performance: [Y ns]
   - Power: [Z mW]

   Focus on improving [AREA/PERFORMANCE/POWER] by:
   [If Area is bottleneck:]
   - Aggressive CSE
   - Resource sharing
   - Register merging
   - Dead code elimination

   [If Performance is bottleneck:]
   - Pipeline insertion (if latency acceptable)
   - Critical path reduction
   - Parallel computation

   [If Power is bottleneck:]
   - Clock gating
   - Operand isolation
   - Glitch reduction

   Preserve module name and all I/O ports. Return ONLY optimized Verilog code.

   Save to prob_1/prob_1_optimized_v2.v
   ```

## Advanced Usage Patterns

### Pattern 1: Analysis Before Optimization

Ask Claude to analyze first:

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

Analyze @prob_1/prob_1.v and identify optimization opportunities:

1. List all optimization techniques applicable
2. Estimate impact of each (high/medium/low)
3. Identify any risks or trade-offs
4. Recommend optimization priority

Do not generate code yet, just provide analysis.
```

Then request optimization based on analysis.

### Pattern 2: Focused Optimization

For specific optimization types:

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

Apply ONLY datapath optimizations to @prob_1/prob_1.v:
- Common Subexpression Elimination (CSE)
- Strength reduction (power-of-2 optimizations)
- Boolean simplification
- Operator sharing

Do not change FSM, memory, or overall structure.
Preserve module interface. Return ONLY optimized code.

Save to prob_1/prob_1_datapath_opt.v
```

### Pattern 3: Incremental Optimization

Apply optimizations step-by-step:

**Step 1 - Safe optimizations:**
```
Apply ONLY these safe optimizations to @prob_1/prob_1.v:
- Dead code elimination
- Constant folding
- Boolean simplification

Save to prob_1/prob_1_step1.v
```

**Step 2 - Area optimizations:**
```
Apply area optimizations to @prob_1/prob_1_step1.v:
- CSE
- Resource sharing
- Register width optimization

Save to prob_1/prob_1_step2.v
```

**Step 3 - Power optimizations:**
```
Apply power optimizations to @prob_1/prob_1_step2.v:
- Clock gating
- Operand isolation

Save to prob_1/prob_1_step3.v
```

## Output Format Requirements

### Correct Output (What Claude Should Generate)

Claude should output ONLY the Verilog code:

```verilog
module prob_1(
    input clk,
    input rst,
    input [7:0] data_in,
    output reg [15:0] data_out
);
    // Optimized logic here
endmodule
```

### Incorrect Output (What to Avoid)

Do NOT output with markdown fences or explanations:

```markdown
Here's the optimized code:

```verilog
module prob_1(...);
...
endmodule
```

The optimizations applied include...
```

### How to Request Correct Format

Always include in your prompt:

```
Return ONLY the complete optimized Verilog/SystemVerilog code.
- No explanatory text
- No markdown fences
- No comments about changes
- Plain text module code only
```

## Quick Reference Commands

### Basic Optimization
```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md
Optimize @prob_X/prob_X.v following all competition rules.
Apply safe optimizations (CSE, dead code, constant folding, strength reduction).
Output ONLY Verilog code to prob_X/prob_X_optimized.v
```

### Area-Focused
```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md
Optimize @prob_X/prob_X_optimized.v for AREA reduction.
Apply: CSE, resource sharing, dead code elimination, register width optimization.
Output ONLY Verilog code to prob_X/prob_X_area_opt.v
```

### Performance-Focused
```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md
Optimize @prob_X/prob_X_optimized.v for PERFORMANCE.
Consider: pipelining (if acceptable), critical path reduction, parallel operations.
Output ONLY Verilog code to prob_X/prob_X_perf_opt.v
```

### Power-Focused
```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md
Optimize @prob_X/prob_X_optimized.v for POWER reduction.
Apply: clock gating, operand isolation, glitch reduction.
Output ONLY Verilog code to prob_X/prob_X_power_opt.v
```

## Tips for Best Results

1. **Always Reference Context**: Start prompts with `@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md`

2. **Be Specific About Focus**: Tell Claude what to optimize (area/performance/power)

3. **Include PPA Feedback**: If you have metrics, share them to guide optimization

4. **Request Analysis First**: For complex designs, ask for analysis before optimization

5. **Iterative Approach**: Start with safe optimizations, then apply targeted ones

6. **Verify Interface**: Always check that module name and ports are unchanged

7. **Review Before Submission**: Manually inspect generated code for correctness

8. **Use File References**: Use `@prob_X/prob_X.v` to reference files directly

9. **Specify Output Location**: Tell Claude where to save the optimized code

10. **Request Plain Output**: Always specify "output ONLY Verilog code, no markdown fences"

## Troubleshooting

### Issue: Claude outputs markdown fences

**Solution**: Explicitly state in prompt:
```
Return ONLY the Verilog code. No markdown fences (no ```), no explanations.
```

### Issue: Module name or ports changed

**Solution**: Emphasize in prompt:
```
CRITICAL: Preserve exact module name and all I/O ports. Do not add, remove, or rename any ports.
```

### Issue: Non-synthesizable code generated

**Solution**: Add to prompt:
```
Use ONLY synthesizable Verilog constructs. No $display, no delays, no non-synthesizable features.
```

### Issue: Too aggressive optimization

**Solution**: Request conservative approach:
```
Apply ONLY safe, conservative optimizations. Do not change overall structure or add complexity.
```

## Example Session

```bash
cd /Users/mashnoor/personal_works/iccd-rtl-optimizer
claude code
```

In Claude CLI:
```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

I have a design in @prob_1/prob_1.v

Step 1: Analyze the design and identify optimization opportunities.
List techniques applicable with estimated impact.

Step 2: Apply safe optimizations:
- Common Subexpression Elimination (CSE)
- Dead code elimination
- Constant folding
- Boolean simplification
- Strength reduction

Step 3: Output optimized code to prob_1/prob_1_optimized.v

Follow all competition rules:
- Preserve module name and ports exactly
- Maintain functional equivalence
- Use only synthesizable constructs
- Output ONLY Verilog code (no markdown, no explanations)
```

Claude will:
1. Analyze the design
2. Apply optimizations
3. Save optimized code to specified location

Then you can review, test, and submit.
