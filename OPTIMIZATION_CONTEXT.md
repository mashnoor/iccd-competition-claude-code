# RTL Optimization Context for Claude

## Competition Rules (MUST FOLLOW)

### Strict Requirements
1. **NO FUNCTIONAL CHANGES**: Output behavior must be IDENTICAL to original for all valid inputs
2. **NO I/O CHANGES**: Cannot add, remove, or rename any ports
3. **PRESERVE MODULE NAMES**: Keep exact module and port names
4. **SINGLE FILE**: All submodules must be inline in the same output file
5. **SYNTHESIZABLE ONLY**: Use only synthesizable SystemVerilog/Verilog constructs
6. **NO UNSUPPORTED FEATURES**: Do not use $display, #delay, or synthesis attributes

### File Requirements
- Submit single .sv file
- Top module name must match original exactly
- File name must match original exactly
- All behavior must remain functionally equivalent

## Optimization Goals

Optimize for Power, Performance, and Area (PPA):
- **Area**: Reduce cell count, logic gates, wiring
- **Performance**: Reduce critical path delay, improve timing
- **Power**: Reduce switching activity, dynamic power, leakage

## Optimization Techniques

### Area Optimization

#### 1. Common Subexpression Elimination (CSE)
Identify identical computations and compute once, reuse result.

**Before:**
```verilog
assign result1 = (a + b) * c;
assign result2 = (a + b) * d;
```

**After:**
```verilog
wire sum_ab = a + b;
assign result1 = sum_ab * c;
assign result2 = sum_ab * d;
```

**Impact**: 10-30% reduction in combinational logic area

#### 2. Resource Sharing
Reuse functional units across non-concurrent operations.

**Before:**
```verilog
always @(posedge clk) begin
    if (state == A) result <= x + y;
    if (state == B) result <= p + q;
end
```

**After:**
```verilog
wire [7:0] op1 = (state == A) ? x : p;
wire [7:0] op2 = (state == A) ? y : q;
always @(posedge clk) result <= op1 + op2;
```

**Impact**: 20-40% area reduction for datapath-heavy designs

#### 3. Dead Code Elimination
Remove unused signals, registers, and logic.

**Impact**: 5-15% area savings

#### 4. Constant Folding and Propagation
Resolve constant values at compile-time, hardwire constants.

**Before:**
```verilog
parameter WIDTH = 8;
assign masked = data & {WIDTH{1'b1}};
```

**After:**
```verilog
assign masked = data;  // Masking with all 1s is identity
```

**Impact**: 5-10% logic reduction

### Performance Optimization

#### 1. Pipelining (Most Powerful)
Insert registers to break long combinational paths.

**Before:**
```verilog
assign result = ((a + b) * (c + d)) + ((e + f) * (g + h));
```

**After:**
```verilog
always @(posedge clk) begin
    // Stage 1
    sum1 <= a + b;
    sum2 <= c + d;
    sum3 <= e + f;
    sum4 <= g + h;
    // Stage 2
    product1 <= sum1 * sum2;
    product2 <= sum3 * sum4;
    // Stage 3
    result <= product1 + product2;
end
```

**Impact**: 2-5× frequency improvement, higher throughput
**Trade-off**: Increased latency, more area (registers)

#### 2. Critical Path Reduction
Simplify longest delay paths.

**Techniques**:
- Tree structures (Wallace trees for adders)
- Logic factoring
- Early computation

**Impact**: 20-40% delay reduction

#### 3. Parallelization
Execute operations in parallel instead of sequentially.

**Impact**: N× throughput for N parallel units

### Power Optimization

#### 1. Clock Gating (Most Effective)
Disable clock to registers when not in use.

**Before:**
```verilog
always @(posedge clk) begin
    if (enable) data_reg <= data_in;
end
```

**After:**
```verilog
wire gated_clk = clk & enable;
always @(posedge gated_clk) begin
    data_reg <= data_in;
end
```

**Impact**: 70%+ dynamic power savings in idle blocks

#### 2. Operand Isolation
Force inputs to stable values when output not needed.

**Before:**
```verilog
assign result = mult_a * mult_b;
```

**After:**
```verilog
assign mult_a_gated = enable ? mult_a : 32'h0;
assign mult_b_gated = enable ? mult_b : 32'h0;
assign result = mult_a_gated * mult_b_gated;
```

**Impact**: 20-40% power savings in large datapaths

#### 3. Glitch Reduction
Eliminate transient signal toggles through pipelining and balanced paths.

**Impact**: 20-40% dynamic power reduction

### Datapath Optimization

#### 1. Strength Reduction
Replace expensive operations with cheaper equivalents.

**Multiplication by Powers of 2:**
```verilog
// Before: assign result = data * 4;
// After: assign result = {data[5:0], 2'b00};  // Left shift by 2
```

**Division by Powers of 2:**
```verilog
// Before: assign quotient = data / 8;
// After: assign quotient = data >> 3;
```

**Multiplication by Constants:**
```verilog
// Before: assign result = data * 5;
// After: assign result = (data << 2) + data;  // 5x = 4x + x
```

**Impact**: 30-50% reduction in arithmetic operator cost

#### 2. Boolean Simplification
Apply Boolean algebra identities to reduce logic.

**Common Patterns:**
- `a & a` → `a`
- `a | a` → `a`
- `a & 1'b1` → `a`
- `a | 1'b0` → `a`
- `a & 1'b0` → `1'b0`
- `a ^ a` → `1'b0`
- `~(~a)` → `a`
- `a & (a | b)` → `a` (Absorption)
- `(a & b) | (a & c)` → `a & (b | c)` (Factoring)

**Impact**: 10-25% combinational logic reduction

#### 3. Datapath Width Optimization
Use minimum required bit-widths, eliminate unused bits.

**Before:**
```verilog
reg [31:0] counter;  // Only counts to 100
```

**After:**
```verilog
reg [6:0] counter;   // 7 bits sufficient for 0-100
```

**Impact**: 10-30% area reduction in datapath

#### 4. Operator Sharing Across Time
Reuse expensive operators when operations don't occur simultaneously.

**Impact**: 40-60% area reduction for shared operators

### FSM Optimization

#### 1. State Minimization
Merge functionally equivalent or redundant states to reduce state count.

**Impact**: 10-30% state register reduction

#### 2. State Encoding Selection

**One-Hot (Best for Performance):**
- One flip-flop per state
- Fast decode logic
- 20-40% performance improvement, 10-20% area increase

**Binary (Best for Area):**
- Minimal flip-flops using binary encoding
- 30-50% fewer flip-flops vs one-hot

**Gray (Best for Power):**
- Only one bit changes per transition
- 20-40% power reduction

### MUX Optimization

#### 1. MUX Reduction
Eliminate or combine multiplexers when possible.

**Identity Elimination:**
```verilog
// Before: assign result = sel ? data : data;
// After: assign result = data;
```

**Impact**: 5-15% logic reduction

#### 2. Factor Out Common MUX Inputs
Extract common computations from MUX branches.

**Before:**
```verilog
assign result = sel ? (a + b + c) : (a + b + d);
```

**After:**
```verilog
wire [7:0] sum_ab = a + b;
assign result = sum_ab + (sel ? c : d);
```

**Impact**: 20-40% logic reduction in datapath MUXes

#### 3. MUX Tree Decomposition
Split large multiplexers into balanced trees of smaller MUXes.

**Impact**: 30-50% delay reduction for large MUXes

#### 4. One-Hot MUX Optimization
For one-hot selects, use OR-reduction instead of case/if.

**Before:**
```verilog
always @(*) begin
    case (sel_onehot)
        4'b0001: out = in0;
        4'b0010: out = in1;
        4'b0100: out = in2;
        4'b1000: out = in3;
        default: out = 8'h00;
    endcase
end
```

**After:**
```verilog
assign out = ({8{sel_onehot[0]}} & in0) |
             ({8{sel_onehot[1]}} & in1) |
             ({8{sel_onehot[2]}} & in2) |
             ({8{sel_onehot[3]}} & in3);
```

**Impact**: 20-40% faster, 10-20% smaller for one-hot selects

#### 5. MUX Width Optimization
Narrow MUX inputs when possible.

**Before:**
```verilog
wire [31:0] data_a = {24'h0, byte_a};
wire [31:0] data_b = {24'h0, byte_b};
wire [31:0] result = sel ? data_a : data_b;
```

**After:**
```verilog
wire [7:0] byte_result = sel ? byte_a : byte_b;
wire [31:0] result = {24'h0, byte_result};
```

**Impact**: 40-60% MUX area reduction

### Memory Optimization

#### 1. Memory Sharing
Combine or time-multiplex multiple memory blocks when access patterns allow.

**Impact**: 40-50% memory area reduction

#### 2. Memory Banking
Split large memories into smaller banks for parallel access and reduced power.

**Impact**: 20-40% power reduction, potential performance improvement

#### 3. Register Packing
Group related signals into vectors.

**Before:**
```verilog
reg flag0, flag1, flag2, flag3;
```

**After:**
```verilog
reg [3:0] flags;
```

**Impact**: 10-20% register area reduction

#### 4. Clock Gating for Memory
Gate clocks to inactive memory banks.

**Impact**: 50-70% memory power reduction when idle

## Optimization Strategy

### Analysis Phase
1. **Identify Module Interface**: Extract all input/output ports
2. **Detect Patterns**: Look for optimization opportunities
   - Repeated expressions → CSE
   - Unused signals → Dead code elimination
   - Constants → Constant folding
   - Large MUXes → Tree decomposition
   - Multiplications/divisions by powers of 2 → Strength reduction
   - Long combinational paths → Pipelining candidates
   - Multiple operators → Resource sharing
   - FSMs → State minimization

### Optimization Phase
1. **Start with Safe Optimizations**:
   - CSE (Common Subexpression Elimination)
   - Dead code elimination
   - Boolean simplification
   - Constant folding

2. **Apply Targeted Optimizations**:
   - Based on identified patterns
   - Focus on critical paths
   - Consider trade-offs (area vs performance vs power)

3. **Verify Functional Equivalence**:
   - Ensure all I/O ports unchanged
   - Ensure module names preserved
   - Check that behavior is identical

### Output Requirements
- Return ONLY the complete optimized Verilog/SystemVerilog code
- No explanatory text before or after the code
- No markdown code fences
- Plain text module code only
- Preserve exact module and port names
- Ensure functional equivalence

## Decision Guidelines

### When to Apply Each Optimization

**Always Safe:**
- Common Subexpression Elimination (CSE)
- Dead code elimination
- Constant folding
- Boolean simplification
- Strength reduction (power-of-2 multiplications)

**Situational:**
- **Pipelining**: When critical path is long, but latency increase is acceptable
- **Resource sharing**: When operations are mutually exclusive in time
- **Clock gating**: When modules have clear enable/idle conditions
- **State minimization**: When FSM has redundant states

**Risky (Use with Caution):**
- **Changing FSM encoding**: May affect synthesis results unpredictably
- **Aggressive pipelining**: Increases latency and area
- **Memory restructuring**: Complex and error-prone

### Trade-off Considerations

| Optimization | Area | Performance | Power | Risk |
|--------------|------|-------------|-------|------|
| CSE | ↓↓ | ↑ | ↓ | Low |
| Dead Code | ↓ | → | ↓ | Low |
| Constant Folding | ↓ | ↑ | ↓ | Low |
| Resource Sharing | ↓↓ | ↓ | ↓ | Medium |
| Pipelining | ↑ | ↑↑↑ | ↑ | Medium |
| Clock Gating | → | → | ↓↓↓ | Medium |
| Strength Reduction | ↓↓ | ↑↑ | ↓ | Low |
| Boolean Simplification | ↓ | ↑ | ↓ | Low |

Legend: ↑ = Increase, ↓ = Decrease, → = Neutral

## Common Pitfalls to Avoid

1. **Changing I/O Interface**: Instant disqualification
2. **Functional Changes**: Will be caught by equivalence checking
3. **Non-Synthesizable Constructs**: `$display`, delays, etc.
4. **Overly Aggressive Optimization**: May introduce bugs
5. **Ignoring Timing**: Focus only on area may hurt performance
6. **Adding Unnecessary Complexity**: Simple is often better

## Verification Checklist

Before outputting optimized code, verify:
- [ ] All input/output ports unchanged
- [ ] Module name(s) unchanged
- [ ] No non-synthesizable constructs
- [ ] Single file (all submodules inline)
- [ ] Functional behavior preserved
- [ ] Applied optimizations are safe and beneficial
