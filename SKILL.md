---
name: questionnaire-analysis
description: Systematic methods for analyzing questionnaire/survey data to extract product insights. Use when analyzing survey responses, calculating demand percentages, performing cross-tabulation analysis, identifying user segments, or prioritizing features based on questionnaire data. Particularly useful for product development, market research, and feature prioritization tasks.
---

# Questionnaire Analysis

Systematic framework for analyzing questionnaire data to inform product decisions.

## Core Analysis Methods

**1. Distribution Analysis**
Calculate response percentages and identify demand patterns.

```python
# Interactive calculator available
python scripts/distribution_calc.py
```

**2. Cross-Tabulation Analysis**
Examine relationships between two categorical variables (e.g., user segment × feature preference).

```python
# Interactive calculator available
python scripts/crosstab_calc.py
```

**3. Segmentation Analysis**
Identify distinct user groups based on response patterns.

**4. Feature Prioritization**
Calculate priority scores based on demand, complexity, revenue impact, and competitive differentiation.

```python
# Interactive calculator with scoring formula
python scripts/priority_calc.py
```

Formula: `Score = (Demand × 5) + (Revenue × 3) + (Competitive × 2) - (Complexity × 1)`

## Workflow

### Step 1: Understand Data Structure
- Identify question types (single-select, multi-select, scale)
- Determine sample size and filtering criteria (e.g., core users)
- Map column names in CSV data

### Step 2: Run Distribution Analysis
Calculate base rates for each response option.

**For multi-select questions:**
- Each option's selection rate = count / total respondents
- Total selections may exceed 100% (users select multiple)

See [references/analysis_methods.md](references/analysis_methods.md#distribution-analysis) for detailed methodology.

### Step 3: Perform Cross-Tabulation
Analyze relationships between variables (e.g., theft experience × patrol area preference).

**Key metrics:**
- Group selection rate: % within specific segment
- Baseline rate: % across all respondents
- Difference: Group rate - Baseline rate
- Ratio: Group rate / Baseline rate

**Identifying significant patterns:**
- Differences >10 percentage points indicate strong correlations
- Ratios >1.5x or <0.7x suggest meaningful behavioral differences

See [references/analysis_methods.md](references/analysis_methods.md#cross-tabulation-analysis) for calculation details.

### Step 4: Extract Insights
Transform data patterns into actionable findings:
- What behaviors differ significantly from baseline?
- Which user segments show unique needs?
- What drives feature prioritization differences?

See [references/analysis_methods.md](references/analysis_methods.md#insight-extraction) for interpretation frameworks.

### Step 5: Structure Output
Use templates to present findings clearly:
- Distribution tables with percentages and rankings
- Cross-tab matrices showing group vs baseline comparisons
- Segmentation profiles with key differentiators
- Prioritized feature lists with tier assignments

See [references/output_templates.md](references/output_templates.md) for markdown table formats.

## Progressive Disclosure

**For quick reference:** Use scripts for common calculations without reading full methodology.

**For detailed guidance:**
- **Methodology deep-dive**: Read [references/analysis_methods.md](references/analysis_methods.md)
- **Output formatting**: Read [references/output_templates.md](references/output_templates.md)
- **Complete example**: Read [references/complete_example.md](references/complete_example.md) for end-to-end analysis walkthrough

## Common Patterns

**Pattern 1: Baseline Comparison**
```
Baseline: 50% of users select Feature A
Segment X: 75% select Feature A (+25 points, 1.5x ratio)
→ Insight: Segment X values Feature A significantly more than average
```

**Pattern 2: Inverse Correlation**
```
Experienced users: 30% select onboarding help
New users: 80% select onboarding help (-50 points, 0.38x ratio)
→ Insight: Onboarding is critical for new users but not experienced users
```

**Pattern 3: Multi-Select Totals**
```
Area A: 45% selection rate
Area B: 52% selection rate
Area C: 38% selection rate
Total: 135% (users select average 1.35 areas)
```

## Key Principles

1. **Always calculate baseline rates first** - Required for meaningful comparisons
2. **Use raw percentages for transparency** - Avoid score conversions unless clearly justified
3. **Identify significant differences** - Focus on patterns >10 percentage points from baseline
4. **Sample size matters** - Note group sizes when interpreting results (small groups = higher variance)
5. **Multi-select requires special handling** - Percentages calculated independently per option

## Quick Start Example

```python
# 1. Calculate baseline (all users)
baseline_rate = users_selecting_feature / total_users

# 2. Calculate group rate (specific segment)
group_rate = segment_users_selecting_feature / segment_size

# 3. Compare
difference = group_rate - baseline_rate  # Percentage points
ratio = group_rate / baseline_rate       # Multiplier

# 4. Interpret
if abs(difference) >= 0.10:  # 10+ percentage points
    print(f"Significant difference: {difference:+.1%}")
    print(f"Group cares {ratio:.2f}x as much as average user")
```

See [references/complete_example.md](references/complete_example.md) for full analysis workflow with realistic data.
