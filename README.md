# Questionnaire Analysis Skill

A systematic framework for analyzing questionnaire/survey data to extract actionable product insights. This Claude Code skill provides interactive calculators, analysis methodologies, and output templates for product managers and researchers.

## 🎯 What This Skill Does

- **Distribution Analysis**: Calculate response percentages and identify demand patterns
- **Cross-Tabulation Analysis**: Examine relationships between categorical variables (e.g., user segment × feature preference)
- **Segmentation Analysis**: Identify distinct user groups based on response patterns
- **Feature Prioritization**: Calculate priority scores based on demand, complexity, revenue impact, and competitive differentiation

## 📦 Installation

### For Claude Code Users

1. Copy the `.skill` file to your Claude skills directory:
```bash
cp questionnaire-analysis.skill ~/.claude/skills/
```

2. Restart Claude Code to load the skill

3. The skill will be available when you mention keywords like:
   - "analyze survey"
   - "questionnaire analysis"
   - "calculate demand percentages"
   - "cross-tabulation"
   - "feature prioritization"

## 🚀 Quick Start

### 1. Distribution Analysis

Calculate what percentage of users selected each option:

```python
python scripts/distribution_calc.py
```

Example:
```
Total users: 100
Feature A selections: 45
→ 45% of users want Feature A
```

### 2. Cross-Tabulation Analysis

Compare selection rates between user segments:

```python
python scripts/crosstab_calc.py
```

Example:
```
Baseline (all users): 50% select Feature A
Experienced users: 75% select Feature A
→ +25 percentage points (1.5x ratio)
→ Insight: Experienced users value Feature A significantly more
```

### 3. Feature Prioritization

Calculate priority scores using weighted formula:

```python
python scripts/priority_calc.py
```

**Formula**: `Score = (Demand × 5) + (Revenue × 3) + (Competitive × 2) - (Complexity × 1)`

## 📚 Documentation Structure

```
questionnaire-analysis/
├── SKILL.md                          # Main skill documentation
├── README.md                         # This file
├── scripts/
│   ├── distribution_calc.py          # Distribution analysis calculator
│   ├── crosstab_calc.py              # Cross-tabulation calculator
│   ├── priority_calc.py              # Feature prioritization calculator
│   └── example.py                    # Usage examples
├── references/
│   ├── analysis_methods.md           # Detailed methodology
│   ├── output_templates.md           # Markdown table formats
│   ├── complete_example.md           # End-to-end walkthrough
│   └── api_reference.md              # Function reference
└── assets/
    ├── distribution_analysis_template.md
    └── crosstab_analysis_template.md

```

## 🎓 Key Concepts

### Distribution Analysis
- Calculate base rates for each response option
- Handle multi-select questions (totals can exceed 100%)
- Identify top-demanded features

### Cross-Tabulation
- Compare segment rates vs. baseline rates
- Identify significant differences (>10 percentage points or 1.5x ratio)
- Understand which user groups care about specific features

### Segmentation
- Group users by behavior patterns
- Profile segments with key differentiators
- Tailor product decisions to specific user groups

### Prioritization
- Combine multiple factors (demand, revenue, competitive advantage, complexity)
- Use weighted scoring formula
- Classify features into tiers (Must-have, Should-have, Nice-to-have)

## 📊 Example Workflow

```python
# Step 1: Load questionnaire data
# (Assuming you have CSV with user responses)

# Step 2: Calculate baseline rates
baseline_rate = users_selecting_feature / total_users

# Step 3: Calculate group rates (for specific segment)
group_rate = segment_users_selecting / segment_size

# Step 4: Compare
difference = group_rate - baseline_rate  # Percentage points
ratio = group_rate / baseline_rate       # Multiplier

# Step 5: Interpret
if abs(difference) >= 0.10:  # 10+ percentage points
    print(f"Significant difference: {difference:+.1%}")
    print(f"Group cares {ratio:.2f}x as much as average user")
```

## 🔍 When to Use This Skill

- **Product Planning**: Prioritize features based on user demand
- **Market Research**: Understand user segments and their preferences
- **User Experience**: Identify pain points and desired improvements
- **Feature Validation**: Quantify demand before building
- **Segmentation Strategy**: Tailor offerings to specific user groups

## 📖 Detailed Documentation

- **[SKILL.md](SKILL.md)**: Complete skill documentation with workflow and principles
- **[references/analysis_methods.md](references/analysis_methods.md)**: Deep dive into methodologies
- **[references/output_templates.md](references/output_templates.md)**: Markdown table formats for presenting results
- **[references/complete_example.md](references/complete_example.md)**: Full end-to-end example

## 🛠️ Requirements

- Python 3.x (for running calculators)
- Claude Code (for skill integration)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## 📄 License

MIT License

## 👤 Author

Created for Claude Code users who need systematic questionnaire analysis capabilities.

## 🔗 Related Resources

- [Claude Code Documentation](https://docs.anthropic.com/claude-code)
- [Survey Analysis Best Practices](references/analysis_methods.md)
- [Feature Prioritization Frameworks](references/complete_example.md#feature-prioritization)

---

**Need help?** Check out [references/complete_example.md](references/complete_example.md) for a complete walkthrough with realistic data.
