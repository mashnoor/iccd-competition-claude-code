# RTL Optimization Checklist for Claude

Use this checklist when optimizing RTL designs. Follow in order to ensure safe, effective optimization.

## Phase 1: Pre-Optimization Analysis

### Interface Extraction
- [ ] Identify module name(s)
- [ ] List all input ports with types and widths
- [ ] List all output ports with types and widths
- [ ] List all inout ports (if any)
- [ ] Note any parameters

### Pattern Detection
- [ ] Identify repeated expressions (CSE candidates)
- [ ] Find unused signals or registers (dead code)
- [ ] Locate constant values (folding candidates)
- [ ] Identify multiplications/divisions by powers of 2 (strength reduction)
- [ ] Find large multiplexers (tree decomposition candidates)
- [ ] Detect resource sharing opportunities (mutually exclusive operations)
- [ ] Identify FSMs (state minimization candidates)
- [ ] Find memory structures (optimization candidates)
- [ ] Locate long combinational paths (pipelining candidates)

### Risk Assessment
- [ ] Check for complex control logic (high risk)
- [ ] Identify critical timing paths
- [ ] Note any unusual constructs
- [ ] Assess overall design complexity

## Phase 2: Safe Optimizations (Always Apply)

### Dead Code Elimination
- [ ] Remove unused wire declarations
- [ ] Remove unused reg declarations
- [ ] Remove assignments to unused signals
- [ ] Remove unused always blocks

### Constant Folding
- [ ] Replace constant expressions with computed values
- [ ] Simplify operations with constant operands
- [ ] Remove redundant masking operations
- [ ] Simplify concatenations with constants

### Boolean Simplification
- [ ] Apply identity laws (a & a → a, a | a → a)
- [ ] Apply annihilator laws (a & 0 → 0, a | 1 → 1)
- [ ] Remove double negations (~~a → a)
- [ ] Apply absorption laws (a & (a | b) → a)
- [ ] Factor common terms ((a & b) | (a & c) → a & (b | c))

### Strength Reduction
- [ ] Replace multiply by 2^N with left shift
- [ ] Replace divide by 2^N with right shift
- [ ] Replace multiply by constant with shift+add
- [ ] Simplify modulo operations with powers of 2

## Phase 3: Targeted Optimizations

### Common Subexpression Elimination (CSE)
- [ ] Identify duplicate computations
- [ ] Create wire for shared expression
- [ ] Replace all occurrences with shared wire
- [ ] Verify correctness of replacement

### MUX Optimization
- [ ] Eliminate identity MUXes (both inputs same)
- [ ] Factor out common terms from MUX inputs
- [ ] Decompose large MUXes into balanced trees
- [ ] Convert one-hot selects to OR-reduction
- [ ] Narrow MUX widths where possible
- [ ] Apply partial MUXing (MUX only changing bits)

### Datapath Optimization
- [ ] Optimize bit widths (use minimum required)
- [ ] Share operators across time (mutually exclusive ops)
- [ ] Factor common arithmetic terms
- [ ] Simplify arithmetic expressions

### FSM Optimization (If FSM Present)
- [ ] Identify and merge redundant states
- [ ] Consider state encoding change (if beneficial)
- [ ] Optimize transition logic
- [ ] Simplify output logic

### Memory Optimization (If Memory Present)
- [ ] Pack related signals into vectors
- [ ] Consider memory sharing (if multiple memories)
- [ ] Right-size FIFO depths
- [ ] Add clock gating for idle memories

## Phase 4: Advanced Optimizations (Situational)

### Resource Sharing
- [ ] Identify mutually exclusive operations
- [ ] Create shared operator
- [ ] Add input multiplexers
- [ ] Route shared output
- [ ] Verify mutual exclusivity preserved

### Clock Gating (Use Carefully)
- [ ] Identify clear enable conditions
- [ ] Add clock gating logic
- [ ] Verify no timing violations introduced
- [ ] Ensure functionality preserved

### Pipelining (Use Carefully)
- [ ] Identify long combinational paths
- [ ] Determine acceptable latency increase
- [ ] Insert pipeline registers
- [ ] Update control logic for latency
- [ ] Verify throughput improvement justifies area increase

## Phase 5: Verification

### Interface Verification
- [ ] Module name unchanged
- [ ] All input ports preserved (name, type, width)
- [ ] All output ports preserved (name, type, width)
- [ ] All inout ports preserved (if any)
- [ ] Port order maintained (if significant)
- [ ] No new ports added

### Code Quality
- [ ] All variables declared before use
- [ ] No latches inferred unintentionally
- [ ] No combinational loops
- [ ] All case statements have defaults
- [ ] No non-synthesizable constructs ($display, delays, etc.)
- [ ] No synthesis directives (if not allowed)

### Functional Equivalence
- [ ] All original functionality preserved
- [ ] Edge cases handled identically
- [ ] Reset behavior unchanged
- [ ] Clock behavior unchanged
- [ ] All outputs computed correctly

### Optimization Impact
- [ ] Area likely reduced or maintained
- [ ] Performance likely improved or maintained
- [ ] Power likely reduced or maintained
- [ ] No unnecessary complexity added
- [ ] All applied optimizations justified

## Phase 6: Output Preparation

### Final Code Check
- [ ] Code is properly formatted
- [ ] No comments about changes (unless requested)
- [ ] Single file (all submodules inline if needed)
- [ ] No markdown fences
- [ ] No explanatory text

### Output Format
- [ ] Output is plain Verilog/SystemVerilog text
- [ ] No markdown formatting
- [ ] No preamble or postamble
- [ ] Ready for direct compilation/synthesis

## Quick Decision Tree

### Should I apply this optimization?

1. **Does it change the interface?**
   - Yes → ❌ DO NOT APPLY
   - No → Continue

2. **Does it preserve functionality?**
   - No → ❌ DO NOT APPLY
   - Yes → Continue

3. **Is it synthesizable?**
   - No → ❌ DO NOT APPLY
   - Yes → Continue

4. **What's the expected impact?**
   - Positive (reduces area/power/delay) → ✅ APPLY
   - Neutral → ✅ OK TO APPLY (if safe)
   - Negative → ⚠️ ONLY IF NECESSARY (e.g., pipeline for timing)

5. **What's the risk level?**
   - Low (CSE, dead code, constant folding) → ✅ APPLY
   - Medium (resource sharing, clock gating) → ⚠️ APPLY CAREFULLY
   - High (aggressive pipelining, FSM restructure) → ⚠️ ONLY IF NEEDED

## Optimization Priority (Default Order)

1. **Dead Code Elimination** - Always safe, always beneficial
2. **Constant Folding** - Always safe, always beneficial
3. **Boolean Simplification** - Always safe, usually beneficial
4. **Strength Reduction** - Always safe, always beneficial
5. **Common Subexpression Elimination** - Low risk, high benefit
6. **MUX Optimization** - Low risk, medium-high benefit
7. **Datapath Width Optimization** - Medium risk, high benefit
8. **Resource Sharing** - Medium risk, high area benefit
9. **FSM Optimization** - Medium risk, variable benefit
10. **Memory Optimization** - Medium-high risk, high benefit
11. **Clock Gating** - Medium risk, high power benefit
12. **Pipelining** - High risk, high performance benefit (with trade-offs)

## Notes for Claude

When asked to optimize:

1. **Read and understand the context** from OPTIMIZATION_CONTEXT.md
2. **Follow this checklist** systematically
3. **Start with safe optimizations** (steps 1-5 in priority list)
4. **Apply targeted optimizations** based on patterns detected
5. **Always verify interface preservation**
6. **Output only the code** (no explanations unless asked)
7. **If uncertain about an optimization**, skip it (safe > optimal)

## Example Checklist for a Simple Design

```
Design: prob_1/prob_1.v
Module: accumulator
Ports: clk (input), rst (input), data_in[7:0] (input), sum_out[15:0] (output)

✓ Phase 1: Analysis
  ✓ Interface extracted
  ✓ Patterns: Found repeated expression (data_in * 2)
  ✓ Risk: Low - simple datapath

✓ Phase 2: Safe Optimizations
  ✓ Dead code: None found
  ✓ Constant folding: None applicable
  ✓ Boolean simplification: None applicable
  ✓ Strength reduction: Applied (data_in * 2 → {data_in, 1'b0})

✓ Phase 3: Targeted Optimizations
  ✓ CSE: Applied to repeated expression
  ✓ MUX: None present
  ✓ Datapath: Width optimized (counter only needs 4 bits)

✓ Phase 4: Advanced
  ✗ Resource sharing: Not applicable
  ✗ Clock gating: Not needed
  ✗ Pipelining: Not needed

✓ Phase 5: Verification
  ✓ Interface unchanged
  ✓ Code quality verified
  ✓ Functional equivalence preserved
  ✓ Improvements: Area reduced ~15%, Performance maintained

✓ Phase 6: Output
  ✓ Plain Verilog output
  ✓ Ready for submission
```
