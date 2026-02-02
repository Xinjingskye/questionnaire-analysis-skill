#!/usr/bin/env python3
"""
Feature Prioritization Calculator

Calculates priority scores based on multiple factors (demand, complexity, revenue impact, etc.)
and generates a ranked feature list with tier assignments.

Usage:
    python priority_calc.py

Example:
    Enter features with their attributes and get a prioritized list.
"""

import sys
from typing import List, Dict, Tuple


def calculate_priority_score(demand_pct: float,
                             complexity: int,
                             revenue_impact: int,
                             competitive_diff: int,
                             weights: Dict[str, float] = None) -> float:
    """
    Calculate priority score for a feature.

    Args:
        demand_pct: User demand as percentage (0-100)
        complexity: Complexity rating (1-5, where 5 is most complex)
        revenue_impact: Revenue impact rating (1-5, where 5 is highest impact)
        competitive_diff: Competitive differentiation rating (1-5, where 5 is most differentiating)
        weights: Custom weights dict with keys: demand, revenue, competitive, complexity

    Returns:
        Priority score (0-10 scale)
    """
    if weights is None:
        weights = {
            'demand': 5.0,
            'revenue': 3.0,
            'competitive': 2.0,
            'complexity': 1.0  # Negative weight
        }

    # Convert demand to 0-1 scale
    demand_decimal = demand_pct / 100.0

    # Calculate raw score
    score = (
        (demand_decimal * weights['demand']) +
        (revenue_impact * weights['revenue']) +
        (competitive_diff * weights['competitive']) -
        (complexity * weights['complexity'])
    )

    # Normalize to 0-10 scale
    max_possible = (1.0 * weights['demand']) + (5 * weights['revenue']) + (5 * weights['competitive']) - (1 * weights['complexity'])
    min_possible = (0.0 * weights['demand']) + (1 * weights['revenue']) + (1 * weights['competitive']) - (5 * weights['complexity'])

    normalized = ((score - min_possible) / (max_possible - min_possible)) * 10

    return max(0, min(10, normalized))  # Clamp to 0-10


def assign_tier(score: float, p0_threshold: float = 7.0, p1_threshold: float = 6.0) -> str:
    """
    Assign priority tier based on score.

    Args:
        score: Priority score (0-10)
        p0_threshold: Minimum score for P0 (MVP must-have)
        p1_threshold: Minimum score for P1 (premium/v1.5)

    Returns:
        Tier string: "P0", "P1", or "P2"
    """
    if score >= p0_threshold:
        return "P0"
    elif score >= p1_threshold:
        return "P1"
    else:
        return "P2"


def generate_priority_table(features: List[Dict]) -> str:
    """
    Generate markdown table with feature priorities.

    Args:
        features: List of dicts with keys: name, demand_pct, complexity, revenue_impact,
                  competitive_diff, score, tier

    Returns:
        Formatted markdown table
    """
    # Sort by score descending
    sorted_features = sorted(features, key=lambda x: x['score'], reverse=True)

    lines = []
    lines.append("| Feature | Demand (%) | Complexity | Revenue Impact | Competitive Diff | Priority Score | Tier |")
    lines.append("|---------|-----------|------------|----------------|------------------|----------------|------|")

    # Complexity labels
    complexity_labels = {1: "Very Low", 2: "Low", 3: "Medium", 4: "High", 5: "Very High"}

    for feature in sorted_features:
        complexity_label = complexity_labels.get(feature['complexity'], str(feature['complexity']))
        tier_display = f"**{feature['tier']}**" if feature['tier'] == "P0" else feature['tier']

        lines.append(
            f"| **{feature['name']}** | "
            f"{feature['demand_pct']:.0f}% | "
            f"{complexity_label} | "
            f"{'⭐' * feature['revenue_impact']} | "
            f"{'⭐' * feature['competitive_diff']} | "
            f"{feature['score']:.1f} | "
            f"{tier_display} |"
        )

    return "\n".join(lines)


def interactive_mode():
    """Run interactive mode for feature prioritization."""
    print("Feature Prioritization Calculator")
    print("=" * 50)
    print()
    print("This tool helps prioritize features based on:")
    print("  - Demand (% of users who want it)")
    print("  - Complexity (1-5 scale, where 5 is most complex)")
    print("  - Revenue Impact (1-5 scale, where 5 is highest)")
    print("  - Competitive Differentiation (1-5 scale, where 5 is most differentiating)")
    print()

    # Collect features
    features = []
    i = 1

    while True:
        print(f"\n--- Feature {i} ---")
        name = input("Feature name (or press Enter to finish): ").strip()
        if not name:
            break

        # Get demand
        while True:
            try:
                demand = float(input("  Demand (% of users, 0-100): ").strip())
                if 0 <= demand <= 100:
                    break
                print("  Please enter a value between 0 and 100")
            except ValueError:
                print("  Please enter a valid number")

        # Get complexity
        while True:
            try:
                complexity = int(input("  Complexity (1=Very Low, 5=Very High): ").strip())
                if 1 <= complexity <= 5:
                    break
                print("  Please enter a value between 1 and 5")
            except ValueError:
                print("  Please enter a valid number")

        # Get revenue impact
        while True:
            try:
                revenue = int(input("  Revenue Impact (1=Low, 5=Critical): ").strip())
                if 1 <= revenue <= 5:
                    break
                print("  Please enter a value between 1 and 5")
            except ValueError:
                print("  Please enter a valid number")

        # Get competitive differentiation
        while True:
            try:
                competitive = int(input("  Competitive Differentiation (1=Low, 5=Very High): ").strip())
                if 1 <= competitive <= 5:
                    break
                print("  Please enter a value between 1 and 5")
            except ValueError:
                print("  Please enter a valid number")

        # Calculate score
        score = calculate_priority_score(demand, complexity, revenue, competitive)
        tier = assign_tier(score)

        features.append({
            'name': name,
            'demand_pct': demand,
            'complexity': complexity,
            'revenue_impact': revenue,
            'competitive_diff': competitive,
            'score': score,
            'tier': tier
        })

        i += 1

    if not features:
        print("\nNo features entered. Exiting.")
        return

    # Display results
    print("\n" + "=" * 50)
    print("PRIORITIZATION RESULTS")
    print("=" * 50 + "\n")

    print(generate_priority_table(features))

    # Show tier summaries
    print("\n" + "=" * 50)
    print("TIER SUMMARIES")
    print("=" * 50 + "\n")

    p0_features = [f for f in features if f['tier'] == 'P0']
    p1_features = [f for f in features if f['tier'] == 'P1']
    p2_features = [f for f in features if f['tier'] == 'P2']

    if p0_features:
        print("**P0 Features (MVP Must-Have)**:")
        for f in sorted(p0_features, key=lambda x: x['score'], reverse=True):
            print(f"  - {f['name']} (score: {f['score']:.1f})")

    if p1_features:
        print("\n**P1 Features (Premium/V1.5)**:")
        for f in sorted(p1_features, key=lambda x: x['score'], reverse=True):
            print(f"  - {f['name']} (score: {f['score']:.1f})")

    if p2_features:
        print("\n**P2 Features (V2.0+)**:")
        for f in sorted(p2_features, key=lambda x: x['score'], reverse=True):
            print(f"  - {f['name']} (score: {f['score']:.1f})")

    # Show formula
    print("\n" + "=" * 50)
    print("SCORING FORMULA")
    print("=" * 50 + "\n")
    print("Score = (Demand × 5) + (Revenue × 3) + (Competitive × 2) - (Complexity × 1)")
    print("Then normalized to 0-10 scale")
    print()
    print("Tier Thresholds:")
    print("  P0 (MVP): Score >= 7.0")
    print("  P1 (Premium): Score >= 6.0")
    print("  P2 (Future): Score < 6.0")


def main():
    """Main entry point."""
    if len(sys.argv) > 1:
        print("This script runs in interactive mode.")
        print(f"Usage: python {sys.argv[0]}")
        sys.exit(1)

    interactive_mode()


if __name__ == "__main__":
    main()
