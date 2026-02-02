# Questionnaire Analysis Methods

This reference provides comprehensive methods for analyzing questionnaire data, particularly for product development and market research contexts.

## Table of Contents

1. [Distribution Analysis](#distribution-analysis)
2. [Cross-Tabulation Analysis](#cross-tabulation-analysis)
3. [Segmentation Analysis](#segmentation-analysis)
4. [Insight Extraction](#insight-extraction)
5. [Statistical Calculations](#statistical-calculations)
6. [Interpretation Frameworks](#interpretation-frameworks)

---

## Distribution Analysis

### Purpose
Understand how responses are distributed across different options or ranges for a single variable.

### Method

1. **Count responses** in each category
2. **Calculate percentages** based on valid sample size (Base=N)
3. **Create distribution table** with columns:
   - Category/Range
   - Count (n)
   - Percentage (%)
   - Interpretation

### Example Structure

```markdown
#### Variable Name (Base=90 users)

| Category | Count | % | Interpretation |
|----------|-------|---|----------------|
| Option A | 30 | 33.3% | Description |
| Option B | 45 | 50.0% | Description |
| Option C | 15 | 16.7% | Description |
```

### Key Patterns to Identify

- **Majority preference**: >50% in single category
- **Polarization**: High percentages in extremes, low in middle
- **Consensus zones**: 60-80% agreement indicates strong preference
- **Fragmentation**: Relatively even distribution suggests diverse needs

---

## Cross-Tabulation Analysis

### Purpose
Reveal relationships and patterns between two or more variables.

### Method

1. **Select primary variable** (rows) and secondary variable (columns)
2. **Calculate frequencies or percentages** for each combination
3. **Compare across groups** to identify patterns
4. **Calculate difference multipliers** for significant contrasts

### Cross-Tab Types

#### Type 1: Demographic × Behavior
**Example**: Income level × Purchase intention

```markdown
| Income | Definitely Yes | Probably Yes | Neutral |
|--------|---------------|--------------|---------|
| <$100K | 3 (38%) | 5 (63%) | 5 (63%) |
| $100K-$200K | 2 (9%) | 8 (35%) | 13 (57%) |
| $200K+ | 8 (24%) | 16 (47%) | 15 (44%) |
```

#### Type 2: Experience × Preference
**Example**: Theft experience × Patrol priority

```markdown
| Area | With Experience | Without Experience | Difference Multiplier |
|------|----------------|--------------------|-----------------------|
| Front yard | 34 (79%) | 9 (21%) | 3.78x |
| Back yard | 35 (67%) | 17 (33%) | 2.06x |
```

**Interpretation**: Calculate `(% with experience) / (% without experience)` to quantify the impact of experience on preferences.

#### Type 3: Product Feature × User Segment
**Example**: Yard structure × Patrol areas

```markdown
| Patrol Area | Enclosed | Open Front+Back | Other |
|-------------|----------|-----------------|-------|
| Front yard | 63% | 53% | 57% |
| Back yard | 68% | 67% | 71% |
| Side yard | 58% | 44% | 43% |
```

---

## Segmentation Analysis

### Purpose
Divide the sample into meaningful groups based on characteristics, behaviors, or needs.

### Common Segmentation Variables

1. **Demographics**: Age, income, location, household size
2. **Psychographics**: Technology adoption level, risk tolerance
3. **Behavioral**: Usage patterns, purchase history, problem-solving style
4. **Product-specific**: Existing equipment, property characteristics

### Segmentation Process

1. **Define segmentation criteria** based on business objectives
2. **Calculate segment sizes** with percentages
3. **Profile each segment** across relevant variables
4. **Identify segment-specific insights**
5. **Prioritize segments** for targeting

### Example: Technology Adoption Segmentation

```markdown
| Segment | % | Key Characteristics | Product Implication |
|---------|---|---------------------|---------------------|
| Innovators | 15% | Early adopters, high risk tolerance | Premium features |
| Early Majority | 35% | Practical, seek proven solutions | Standard version |
| Late Majority | 40% | Conservative, need reassurance | Simplified interface |
| Laggards | 10% | Skeptical, prefer manual control | Optional manual mode |
```

---

## Insight Extraction

### Framework: Data → Insight → Action

#### Level 1: Observation
**What the data says** (descriptive)

Example: "68% of users can accept 30+ minutes for mapping"

#### Level 2: Interpretation
**What it means** (analytical)

Example: "Users prioritize quality over speed; they understand complex mapping requires time"

#### Level 3: Implication
**What to do about it** (actionable)

Example:
- Set MVP mapping time target: 30-45 minutes
- Communicate "thorough mapping = accurate patrol" in onboarding
- No need to over-optimize for sub-15-minute mapping

### Insight Quality Checklist

- ✅ **Specific**: Quantified with exact percentages
- ✅ **Contextual**: Compared against benchmarks or expectations
- ✅ **Surprising**: Challenges assumptions or reveals non-obvious patterns
- ✅ **Actionable**: Leads directly to product/business decisions
- ✅ **Validated**: Supported by multiple data points or cross-tabs

### Insight Categories

1. **Market Opportunity**: Unmet needs, gaps in solutions
2. **Product Requirements**: Must-have vs. nice-to-have features
3. **User Segmentation**: Different user types and their needs
4. **Pricing Sensitivity**: Willingness to pay, value perception
5. **Adoption Barriers**: Concerns, friction points, objections
6. **Competitive Positioning**: Differentiation opportunities

---

## Statistical Calculations

### Essential Metrics

#### 1. Base Sample Size
Always note the valid sample size for each analysis:

```
Base = N core users
```

Exclude invalid responses (e.g., incomplete surveys, failed attention checks).

#### 2. Percentage Calculation

```
Percentage = (Count / Base) × 100%
```

Round to 1 decimal place for percentages.

#### 3. Weighted Average

For rating scales (1-5):

```
Weighted Avg = Σ(Rating × Count) / Total Count
```

Example:
```
5-star: 30 users
4-star: 40 users
3-star: 20 users
Weighted Avg = (5×30 + 4×40 + 3×20) / 90 = 4.11
```

#### 4. Cumulative Percentage

For ranges (e.g., time acceptance):

```markdown
| Range | Count | % | Cumulative % |
|-------|-------|---|--------------|
| <15min | 5 | 5.6% | 5.6% |
| 15-30min | 24 | 26.7% | 32.3% |
| 30-50min | 27 | 30.0% | 62.3% |
| >50min | 34 | 37.8% | 100.0% |
```

Insight: "62.3% accept ≤50 minutes"

#### 5. Multi-Select Totals

For questions allowing multiple answers:

```
Total selections = Σ(all choices)
% per option = (Option count / Base) × 100%
```

Note: Percentages sum to >100% for multi-select questions.

#### 6. Difference Multiplier

Compare two groups:

```
Multiplier = (Group A %) / (Group B %)
```

Example: If 79% of theft victims prioritize front yard vs. 21% of non-victims:
```
Multiplier = 79% / 21% = 3.76x
```

Interpretation: Theft victims are 3.76x more likely to prioritize front yard patrol.

---

## Interpretation Frameworks

### Framework 1: Threshold Interpretation

| Percentage | Interpretation |
|------------|----------------|
| **>70%** | Strong consensus, clear priority |
| **50-70%** | Majority preference, key consideration |
| **30-50%** | Significant minority, cannot ignore |
| **10-30%** | Niche need, potential differentiation |
| **<10%** | Edge case, deprioritize unless strategic |

### Framework 2: Opportunity Scoring

Evaluate features/segments using:

1. **Demand (%)**: How many users want it
2. **Intensity**: How strongly they want it (rating scale)
3. **Willingness to Pay**: Price sensitivity
4. **Competitive Gap**: Unmet by existing solutions

```
Opportunity Score = (Demand × Intensity × WTP × Gap) / 4
```

Prioritize high-scoring opportunities.

### Framework 3: Segment Value Matrix

| | High Purchase Intent | Low Purchase Intent |
|---------------|----------------------|--------------------|
| **High Volume** | **Prime Target** | Nurture & Educate |
| **Low Volume** | Premium/Niche | Ignore |

Example:
- **Prime Target**: 3-8 camera users with theft experience ($250K+ income)
- **Premium/Niche**: Multi-property owners (20% of users, high LTV)

### Framework 4: Feature Prioritization

```markdown
| Feature | Demand (%) | Complexity | Priority |
|---------|-----------|------------|----------|
| Smart home integration | 40% | Low | **P0** |
| Skip closed areas | 40% | Zero | **P0** |
| Mechanical arm | 32% | High | **P1** |
| Indoor patrol | 28% | Medium | **P2** |
```

**Priority Logic**:
- **P0**: High demand + Low/Zero complexity
- **P1**: High demand OR strategic differentiator
- **P2**: Niche demand OR high complexity

### Framework 5: Insight Validation

Use triangulation to validate insights:

1. **Multiple data points**: Does the insight appear across different questions?
2. **Cross-tabs consistency**: Do related cross-tabs support the conclusion?
3. **Qualitative alignment**: Do open-ended responses confirm the pattern?
4. **External benchmarks**: How does it compare to industry standards?

Example:
- Insight: "Users prioritize back yard patrol"
- Validation:
  - Direct question: 68% select back yard (✅)
  - Cross-tab: All yard types show 67-71% back yard priority (✅)
  - Open responses: "Intruders target back yard" appears 23 times (✅)
  - Industry: Ring doorbell data shows 65% of intrusions via back (✅)

---

## Analysis Workflow Summary

1. **Prepare data**: Clean responses, establish Base sample size
2. **Distribution analysis**: Understand single-variable patterns
3. **Cross-tabulation**: Reveal multi-variable relationships
4. **Segmentation**: Identify and profile user groups
5. **Extract insights**: Move from observation → interpretation → implication
6. **Validate findings**: Check consistency across multiple data points
7. **Prioritize actions**: Use frameworks to rank opportunities
8. **Document**: Create clear tables with interpretation columns
