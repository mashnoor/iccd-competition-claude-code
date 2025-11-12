# Claude-Powered RTL Optimizer

A context-driven approach to RTL optimization for the ICCD Hardware Design Challenge using Claude CLI.

## Overview

Instead of using automated agents with API calls, this approach leverages Claude CLI with comprehensive context files to perform expert RTL optimization. You interact directly with Claude, providing context and receiving optimized designs.

## Key Advantages

1. **Direct Control**: You guide the optimization process
2. **Transparency**: See exactly what optimizations are applied
3. **Flexibility**: Easily adjust focus (area vs performance vs power)
4. **Iterative**: Incorporate PPA feedback between iterations
5. **No API Costs**: Uses Claude CLI subscription

## Directory Structure

```
optimizer-agent-simple-claude/
├── README.md                      # This file
├── OPTIMIZATION_CONTEXT.md        # Comprehensive optimization knowledge base
├── WORKFLOW.md                    # Detailed workflow and usage patterns
└── OPTIMIZATION_CHECKLIST.md      # Systematic checklist for optimization
```

## Quick Start

### 1. Setup Your Problem

Create a problem folder with your RTL design:

```bash
mkdir prob_1
cp your_design.v prob_1/prob_1.v
```

### 2. Launch Claude CLI

```bash
cd /Users/mashnoor/personal_works/iccd-rtl-optimizer
claude code
```

### 3. Request Optimization

In Claude CLI, type:

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

Please optimize the RTL code in @prob_1/prob_1.v

Follow all competition rules (preserve interface, maintain functionality, synthesizable only).

Apply safe optimizations:
- Common Subexpression Elimination (CSE)
- Dead code elimination
- Constant folding
- Boolean simplification
- Strength reduction

Output ONLY the optimized Verilog code (no markdown fences, no explanations).
Save to prob_1/prob_1_optimized.v
```

### 4. Review and Submit

```bash
# Review the optimized code
cat prob_1/prob_1_optimized.v

# Verify interface unchanged
diff <(grep "^module\|input\|output" prob_1/prob_1.v) \
     <(grep "^module\|input\|output" prob_1/prob_1_optimized.v)

# Rename for submission
cp prob_1/prob_1_optimized.v prob_1_submission.v
```

## Files Explained

### OPTIMIZATION_CONTEXT.md

Contains comprehensive optimization knowledge:
- Competition rules (MUST follow)
- Optimization techniques with examples (area, performance, power)
- Datapath, FSM, MUX, and memory optimization patterns
- Decision guidelines and trade-offs
- Common pitfalls to avoid
- Verification checklist

**When to use**: Reference this in EVERY optimization request to provide Claude with full context.

### WORKFLOW.md

Detailed workflow documentation:
- Step-by-step instructions for basic and advanced usage
- Example prompts for different optimization scenarios
- Output format requirements
- Troubleshooting common issues
- Tips for best results

**When to use**: Read this when you need guidance on how to structure your prompts or handle specific scenarios.

### OPTIMIZATION_CHECKLIST.md

Systematic checklist for Claude to follow:
- Pre-optimization analysis steps
- Safe optimizations (always apply)
- Targeted optimizations (situational)
- Advanced optimizations (careful use)
- Verification steps
- Decision tree for optimization selection

**When to use**: Reference this if you want Claude to follow a systematic, thorough approach.

## Usage Patterns

### Pattern 1: Quick Optimization (Recommended for First Iteration)

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

Optimize @prob_X/prob_X.v
Apply safe optimizations: CSE, dead code, constant folding, strength reduction, boolean simplification
Follow competition rules (preserve interface, maintain functionality)
Output ONLY Verilog code to prob_X/prob_X_optimized.v
```

### Pattern 2: Targeted Optimization with PPA Feedback

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

Previous PPA from @prob_X/ppa.txt shows high area usage.

Optimize @prob_X/prob_X_optimized.v for AREA reduction:
- Aggressive CSE
- Resource sharing
- Register width optimization
- Dead code elimination

Preserve interface. Output ONLY Verilog code to prob_X/prob_X_area_opt.v
```

### Pattern 3: Analysis-First Approach

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md
@optimizer-agent-simple-claude/OPTIMIZATION_CHECKLIST.md

Step 1: Analyze @prob_X/prob_X.v systematically using the checklist
- Extract interface
- Detect optimization patterns
- Assess risks
- Recommend optimizations with estimated impact

Step 2: Based on analysis, apply recommended optimizations
Output ONLY Verilog code to prob_X/prob_X_optimized.v
```

## How It Works

### Context-Driven Optimization

1. **You provide context**: Reference OPTIMIZATION_CONTEXT.md in your prompt
2. **Claude receives knowledge**: Full optimization techniques, rules, and guidelines
3. **Claude analyzes**: Identifies patterns and optimization opportunities
4. **Claude optimizes**: Applies safe, beneficial transformations
5. **Claude outputs**: Clean, optimized Verilog code ready for submission

### Iterative Refinement

```
Iteration 1: Safe optimizations → Submit → Get PPA
         ↓
Iteration 2: Targeted optimization (based on PPA bottleneck) → Submit → Get PPA
         ↓
Iteration 3: Fine-tuning → Submit → Get PPA
         ↓
Repeat until optimal
```

## Best Practices

### Do's

✅ **Always reference OPTIMIZATION_CONTEXT.md** in your prompts
✅ **Specify output format** explicitly (no markdown fences)
✅ **Start with safe optimizations** before aggressive ones
✅ **Include PPA feedback** from previous iterations
✅ **Verify interface preservation** after each optimization
✅ **Review generated code** before submission
✅ **Be specific about focus** (area/performance/power)

### Don'ts

❌ **Don't skip the context reference** - Claude needs the knowledge base
❌ **Don't request risky optimizations** without understanding trade-offs
❌ **Don't trust blindly** - always review generated code
❌ **Don't submit without verification** - check interface and functionality
❌ **Don't ignore PPA feedback** - use it to guide next iteration

## Example Session

### First Iteration

```bash
cd /Users/mashnoor/personal_works/iccd-rtl-optimizer
claude code
```

In Claude:
```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

Optimize @prob_1/prob_1.v

Apply safe optimizations:
- CSE, dead code elimination, constant folding
- Boolean simplification, strength reduction
- MUX optimizations, width optimization

Competition rules:
- Preserve exact module name and all ports
- Maintain functional equivalence
- Synthesizable constructs only

Output ONLY Verilog code (no markdown, no explanations) to prob_1/prob_1_optimized.v
```

**Result**: `prob_1/prob_1_optimized.v` created with safe optimizations applied

### Review and Submit

```bash
# Check interface
diff <(grep "^module" prob_1/prob_1.v) <(grep "^module" prob_1/prob_1_optimized.v)

# Submit to platform
cp prob_1/prob_1_optimized.v submission.v
# Upload submission.v to competition platform
```

### Second Iteration with PPA Feedback

Suppose PPA shows:
- Area: 1234 units (good)
- Performance: 8.5 ns (needs improvement)
- Power: 45 mW (acceptable)

```bash
# Save PPA
echo "Area: 1234 units
Performance: 8.5 ns (critical path too long)
Power: 45 mW" > prob_1/ppa.txt
```

In Claude:
```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

Current PPA from @prob_1/ppa.txt shows performance bottleneck (8.5 ns delay).

Optimize @prob_1/prob_1_optimized.v for PERFORMANCE:
- Identify and reduce critical paths
- Apply logic factoring
- Consider light pipelining if beneficial
- Maintain area and power

Preserve interface. Output ONLY Verilog code to prob_1/prob_1_perf_opt.v
```

**Result**: `prob_1/prob_1_perf_opt.v` with performance-focused optimizations

## Troubleshooting

### Issue: Claude outputs explanations with the code

**Problem**: You get:
```
Here's the optimized code:
```verilog
module ...
```

**Solution**: Be more explicit in prompt:
```
Output format: Return ONLY the Verilog code itself.
Do not include:
- Markdown code fences (no ```)
- Explanatory text
- Comments about changes
Just the raw Verilog module code.
```

### Issue: Module name or ports changed

**Problem**: Interface doesn't match original

**Solution**: Emphasize preservation:
```
CRITICAL REQUIREMENT:
- Module name must be exactly: [module_name]
- Preserve ALL ports: [list ports]
- Do not add, remove, or rename any ports
```

### Issue: Non-synthesizable code

**Problem**: Code contains `$display`, delays, etc.

**Solution**: Specify constraints:
```
Constraints:
- Use ONLY synthesizable Verilog constructs
- No system tasks ($display, $monitor, etc.)
- No timing delays (#)
- No initial blocks for synthesis
```

## Tips for Competition Day

1. **Prepare Context**: Ensure OPTIMIZATION_CONTEXT.md is accessible and up-to-date

2. **Start Conservative**: First iteration uses only safe optimizations

3. **Monitor PPA Trends**: Track improvements across iterations

4. **Quick Iterations**: Use simple prompts for fast turnaround

5. **Have Fallbacks**: Keep previous versions in case new optimization regresses

6. **Verify Everything**: Always check interface and run basic syntax checks

7. **Use Analysis Mode**: For complex designs, ask Claude to analyze first

## Advanced Techniques

### Multi-Focus Optimization

```
@optimizer-agent-simple-claude/OPTIMIZATION_CONTEXT.md

Optimize @prob_X/prob_X.v with balanced approach:
- Primary: Area reduction (CSE, resource sharing, width optimization)
- Secondary: Power efficiency (minimal clock gating where safe)
- Maintain: Performance (do not increase critical path)

Output ONLY Verilog to prob_X/prob_X_balanced.v
```

### Conservative vs Aggressive

**Conservative** (for stable designs):
```
Apply ONLY these safe optimizations:
- Dead code elimination
- Constant folding
- Boolean simplification
No structural changes.
```

**Aggressive** (when PPA improvement needed):
```
Apply aggressive optimizations:
- Extensive CSE and resource sharing
- FSM restructuring
- Clock gating
- Light pipelining if beneficial
```

## Quick Reference

| Optimization Type | Risk Level | Impact | When to Use |
|------------------|------------|--------|-------------|
| Dead Code Elimination | Low | Medium | Always |
| Constant Folding | Low | Low-Medium | Always |
| Boolean Simplification | Low | Medium | Always |
| Strength Reduction | Low | High | Always |
| CSE | Low | High | Always |
| MUX Optimization | Low-Medium | High | When MUXes present |
| Resource Sharing | Medium | High (Area) | When mutually exclusive ops |
| Clock Gating | Medium | High (Power) | When clear enable conditions |
| Pipelining | High | High (Perf) | When timing critical |

## Getting Help

If Claude's output isn't what you expected:

1. **Refine your prompt**: Be more specific about requirements
2. **Break down request**: Ask for analysis first, then optimization
3. **Specify constraints**: Clearly state what must be preserved
4. **Provide examples**: Show desired output format
5. **Iterate**: Start with simple request, refine based on results

## Success Metrics

Track your optimization effectiveness:

| Metric | Target |
|--------|--------|
| Interface Preservation | 100% (critical) |
| Functional Equivalence | 100% (critical) |
| Area Improvement | 15-40% |
| Performance Improvement | 10-30% |
| Power Improvement | 10-40% |
| Iteration Time | <5 minutes |

## Summary

This Claude-powered approach provides:
- **Expert knowledge** via comprehensive context
- **Flexible control** over optimization strategy
- **Transparent process** you can understand and verify
- **Rapid iteration** with PPA feedback
- **Cost-effective** solution using Claude CLI

**Ready to optimize? Start with Pattern 1 (Quick Optimization) and iterate based on results!**
