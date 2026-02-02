# Analysis Output Templates

This reference provides templates for structuring questionnaire analysis outputs in a clear, actionable format.

## Table of Contents

1. [Distribution Analysis Template](#distribution-analysis-template)
2. [Cross-Tabulation Template](#cross-tabulation-template)
3. [Segmentation Profile Template](#segmentation-profile-template)
4. [Insight Summary Template](#insight-summary-template)
5. [Executive Summary Template](#executive-summary-template)
6. [Best Practices](#best-practices)

---

## Distribution Analysis Template

### Structure

```markdown
### [Section Number] [Variable Name] Analysis ([Question ID])

#### [Descriptive Subtitle] (Base=N [target users])

| [Category/Range] | Count | % | [Interpretation Column] |
|------------------|-------|---|------------------------|
| Category 1 | n | xx.x% | Description |
| Category 2 | n | xx.x% | Description |
| Category 3 | n | xx.x% | Description |

**Key Findings**:
- ✅ **[Main insight]**: [Quantified finding with interpretation]
- ✅ **[Supporting insight]**: [Additional pattern]
- ⚠️ **[Warning/Risk]**: [Caution or challenge identified]

**[Product/Business] Implications**:
1. [Specific action item based on data]
2. [Another action item]
3. [Strategic recommendation]
```

### Example

```markdown
### 10.1 Mapping Time Tolerance Analysis (Q7)

#### Time Expectation Distribution (Base=90 core users)

| Time Range | Count | % | Interpretation |
|------------|-------|---|----------------|
| **< 15 minutes** | 5 | 5.6% | Speed-priority users |
| **15-30 minutes** | 24 | 26.7% | Standard expectation |
| **30-50 minutes** | 27 | 30.0% | Willing to invest time for performance |
| **> 50 minutes** | 34 | 37.8% | Accuracy-priority users |

**Key Findings**:
- ✅ **68% accept 30+ minutes**: Most users understand mapping takes time
- ✅ **37.8% accept 50+ minutes**: Users willing to wait for quality
- ⚠️ **Only 5.6% require <15 minutes**: Fast mapping is not a critical need

**Product Implications**:
1. Set MVP target at **30-45 minutes** (covers 94.4% of users)
2. Offer "Quick Mode" (15 min) and "Precision Mode" (60 min) as options
3. Communicate "More thorough mapping = More accurate patrol" in onboarding
```

---

## Cross-Tabulation Template

### Structure

```markdown
### [Section Number] Cross-Analysis: [Variable A] × [Variable B]

#### [Descriptive Title]

| [Variable B →] | Group 1 | Group 2 | Group 3 | [Metric Column] |
|---------------|---------|---------|---------|-----------------|
| **Row 1** | value | value | value | metric |
| **Row 2** | value | value | value | metric |

**Key Insights**:
1. **[Primary pattern]**: [Quantified observation with interpretation]
2. **[Secondary pattern]**: [Additional finding]
3. **[Surprising finding]**: [Counterintuitive result]

**[Strategy Type] Strategy**:
- [Specific recommendation for Group 1]
- [Specific recommendation for Group 2]
```

### Example

```markdown
### 10.6 Cross-Analysis: Theft Experience × Patrol Priority

#### Security Incident Impact on Patrol Needs

| Patrol Area | With Theft Experience | Without Experience | Difference Multiplier |
|-------------|----------------------|--------------------|-----------------------|
| **Front yard** | 34 (79%) | 9 (21%) | 3.78x |
| **Back yard** | 35 (67%) | 17 (33%) | 2.06x |
| **Side yard** | 24 (71%) | 12 (29%) | 2.00x |
| **Garage/Storage** | 13 (62%) | 8 (38%) | 1.63x |
| **Camera blind spots** | 32 (68%) | 15 (32%) | 2.13x |

**Key Insights**:
1. **Front yard shows highest impact**: Users with theft experience are 3.78x more focused on front yard
2. **Back yard is universal priority**: Smallest differential (2.06x) means even non-victims recognize risk
3. **Blind spots have 2.13x gap**: Theft victims deeply understand surveillance gaps

**Marketing Strategy**:
- For **theft victims**: Emphasize "Front yard + blind spot complete coverage"
- For **prevention-focused users**: Highlight "Back yard is highest-risk intrusion point"
```

---

## Segmentation Profile Template

### Structure

```markdown
### [Segment Name]

**Profile**:
- **Size**: N users (XX%)
- **Key Demographics**: [Age/Income/Location characteristics]
- **Psychographics**: [Technology adoption, risk profile, values]
- **Behavioral Traits**: [Usage patterns, decision-making style]

**Needs & Pain Points**:
1. [Primary need]
2. [Secondary need]
3. [Main pain point]

**Product Preferences**:
| Feature | Importance | Preferred Implementation |
|---------|-----------|-------------------------|
| Feature A | ⭐⭐⭐⭐⭐ | [Specific preference] |
| Feature B | ⭐⭐⭐ | [Specific preference] |

**Recommended Offering**:
- **Product Tier**: [Standard/Professional/Premium]
- **Price Point**: $XXX
- **Key Features**: [Feature 1], [Feature 2], [Feature 3]
- **Messaging**: "[Value proposition tailored to segment]"

**Acquisition Strategy**:
- **Channels**: [Where to reach them]
- **Messaging Hooks**: [What resonates]
- **Conversion Tactics**: [How to close]
```

### Example

```markdown
### High-Value Security Conscious

**Profile**:
- **Size**: 26 users (29%)
- **Key Demographics**: $250K+ household income, 3-8 existing cameras, own enclosed yards
- **Psychographics**: Early adopters, willing to invest in premium solutions
- **Behavioral Traits**: Have experienced security incidents, proactive vs. reactive

**Needs & Pain Points**:
1. Complete property coverage with no blind spots
2. Integration with existing smart home ecosystem
3. Indoor/outdoor flexibility without compromising privacy

**Product Preferences**:
| Feature | Importance | Preferred Implementation |
|---------|-----------|-------------------------|
| Smart home integration | ⭐⭐⭐⭐⭐ | Native API support for Ring, Nest, HomeKit |
| Mechanical door opening | ⭐⭐⭐⭐ | Built-in articulated arm |
| Multi-floor patrol | ⭐⭐⭐⭐ | Stair-climbing capability |

**Recommended Offering**:
- **Product Tier**: Premium Edition
- **Price Point**: $1,999
- **Key Features**: Mechanical arm, smart home hub, multi-property management
- **Messaging**: "Military-grade security for properties that demand perfection"

**Acquisition Strategy**:
- **Channels**: Luxury home publications, smart home forums, security conferences
- **Messaging Hooks**: "Fill the gaps your 8 cameras miss" / "Complete autonomous perimeter"
- **Conversion Tactics**: Free site assessment, white-glove installation, 90-day trial
```

---

## Insight Summary Template

### Structure

```markdown
### [Section Number] [Analysis Type]: [Descriptive Title]

**Context**: [Brief background on what was analyzed and why]

**Methodology**: [Data source, sample size, analysis technique]

**Key Findings**:

1. **[Finding Category 1]**
   - 📊 **Data**: [Quantified observation]
   - 💡 **Insight**: [Interpretation and meaning]
   - ➡️ **Implication**: [What to do about it]

2. **[Finding Category 2]**
   - 📊 **Data**: [Quantified observation]
   - 💡 **Insight**: [Interpretation and meaning]
   - ➡️ **Implication**: [What to do about it]

**Strategic Recommendations**:

| Priority | Action Item | Owner | Timeline | Impact |
|----------|------------|-------|----------|--------|
| P0 | [Immediate action] | [Team] | [When] | [Expected outcome] |
| P1 | [Important action] | [Team] | [When] | [Expected outcome] |
| P2 | [Future consideration] | [Team] | [When] | [Expected outcome] |

**Success Metrics**:
- [How to measure if recommendations are working]
- [KPI to track]
```

---

## Executive Summary Template

### Structure

```markdown
## Executive Summary: [Analysis Title]

### Research Overview

| Parameter | Detail |
|-----------|--------|
| **Objective** | [What questions we aimed to answer] |
| **Sample** | N [target audience] |
| **Methodology** | [Survey/Interview type] |
| **Analysis Date** | [Date range] |

### Top Insights (TL;DR)

1. 🎯 **[Insight 1]**: [One-sentence takeaway]
2. 💰 **[Insight 2]**: [One-sentence takeaway]
3. ⚠️ **[Insight 3]**: [One-sentence takeaway]

### Market Opportunity

```
Total Addressable Market: [N users with Y characteristic]
Serviceable Market: [N users in feasible segments]
Target Market (Year 1): [N users with highest propensity]

Revenue Potential: [Calculation]
```

### Strategic Pillars

#### 1. Product Strategy
- **Must-Have Features**: [Feature A], [Feature B]
- **Differentiators**: [Feature C], [Feature D]
- **Deferred to V2**: [Feature E], [Feature F]

#### 2. Segmentation & Targeting
- **Primary**: [Segment name] (XX% of market, $X,XXX price point)
- **Secondary**: [Segment name] (XX% of market, $XXX price point)
- **Future**: [Segment name] (XX% of market, opportunities)

#### 3. Pricing & Positioning
| Tier | Price | Target Segment | Core Features |
|------|-------|----------------|---------------|
| Standard | $XXX | [Segment] (XX%) | [Features] |
| Professional | $X,XXX | [Segment] (XX%) | [Features] |
| Premium | $X,XXX | [Segment] (XX%) | [Features] |

#### 4. Go-to-Market
- **Launch Message**: "[Value proposition]"
- **Primary Channels**: [Channel 1], [Channel 2]
- **Activation Strategy**: [Approach]

### Critical Success Factors

✅ **Do This**:
1. [Critical action]
2. [Critical action]

⚠️ **Avoid This**:
1. [Common pitfall]
2. [Risk to mitigate]

### Next Steps

| Phase | Timeline | Key Activities | Output |
|-------|----------|----------------|--------|
| Phase 1 | [Dates] | [Activities] | [Deliverable] |
| Phase 2 | [Dates] | [Activities] | [Deliverable] |
```

---

## Best Practices

### Writing Style

1. **Use emojis strategically**:
   - ✅ for positive findings
   - ⚠️ for warnings/risks
   - 💡 for insights
   - 🎯 for targeting/focus
   - 💰 for revenue/pricing
   - 📊 for data/metrics

2. **Bold key numbers**: Always bold percentages and critical metrics in text

3. **Active voice**: "Users prefer X" not "X is preferred by users"

4. **Specific language**: "30% accept" not "Some users accept"

### Table Formatting

1. **Column headers**: Bold and descriptive
2. **Row labels**: Bold for primary categories
3. **Percentages**: One decimal place (e.g., 33.3%)
4. **Interpretation column**: Last column for context
5. **Visual separation**: Use | dividers consistently

### Insight Quality

**Good Insight**:
> ✅ "68% of users accept 30+ minute mapping time, indicating they prioritize accuracy over speed. This allows us to set MVP target at 35 minutes without risking satisfaction."

**Poor Insight**:
> ❌ "Most users can wait for mapping" (vague, not actionable)

### Section Structure

Every analysis section should have:

1. **Descriptive title** with question reference
2. **Table with data** (counts, percentages, interpretation)
3. **Key findings** (3-5 bullet points with ✅/⚠️/💡)
4. **Implications** (actionable recommendations)

### Cross-Referencing

Link related sections:

```markdown
This finding aligns with Section 10.3's insight on patrol priorities.

For pricing implications, see Section 10.10's income analysis.
```

### Visual Hierarchy

```markdown
## Chapter-level heading

### Section-level heading

#### Subsection-level heading

| Table |
|-------|

**Key Findings**: (bold)
- Bullet points

Regular paragraph text.
```

---

## Common Pitfalls to Avoid

1. **Data dumping**: Don't just show numbers without interpretation
2. **Missing Base**: Always specify (Base=N users) for context
3. **Over-rounding**: Use 33.3%, not 33% or "about one-third"
4. **No implications**: Every finding should lead to action
5. **Burying the lead**: Put key insights first, details second
6. **Inconsistent formatting**: Maintain table structure across sections
7. **Assuming causation**: "Associated with" not "causes"
8. **Ignoring qualitative**: Supplement numbers with user quotes when available
