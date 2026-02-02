#!/usr/bin/env python3
"""
Distribution Analysis Calculator

Calculates percentages and generates markdown tables for distribution analysis.
Useful for analyzing single-variable questionnaire responses.

Usage:
    python distribution_calc.py

Example:
    Enter counts for categories and get formatted table with percentages.
"""

import sys
from typing import List, Tuple


def calculate_distribution(categories: List[Tuple[str, int]], base: int = None) -> List[Tuple[str, int, float]]:
    """
    Calculate percentage distribution for categories.

    Args:
        categories: List of (category_name, count) tuples
        base: Total sample size (if None, sum of all counts)

    Returns:
        List of (category_name, count, percentage) tuples
    """
    if base is None:
        base = sum(count for _, count in categories)

    if base == 0:
        raise ValueError("Base cannot be zero")

    results = []
    for category, count in categories:
        percentage = (count / base) * 100
        results.append((category, count, percentage))

    return results


def generate_markdown_table(results: List[Tuple[str, int, float]],
                            base: int,
                            interpretation_col: str = "Interpretation") -> str:
    """
    Generate markdown table from distribution results.

    Args:
        results: List of (category, count, percentage) tuples
        base: Sample size
        interpretation_col: Name for interpretation column

    Returns:
        Formatted markdown table string
    """
    lines = []
    lines.append(f"#### Distribution Analysis (Base={base} users)\n")
    lines.append(f"| Category | Count | % | {interpretation_col} |")
    lines.append("|----------|-------|---|" + "-" * (len(interpretation_col) + 2) + "|")

    for category, count, percentage in results:
        lines.append(f"| **{category}** | {count} | {percentage:.1f}% | [Add interpretation] |")

    return "\n".join(lines)


def calculate_cumulative(results: List[Tuple[str, int, float]]) -> List[Tuple[str, int, float, float]]:
    """
    Add cumulative percentages to distribution results.

    Args:
        results: List of (category, count, percentage) tuples

    Returns:
        List of (category, count, percentage, cumulative_percentage) tuples
    """
    cumulative = 0
    cumulative_results = []

    for category, count, percentage in results:
        cumulative += percentage
        cumulative_results.append((category, count, percentage, cumulative))

    return cumulative_results


def interactive_mode():
    """Run interactive mode for entering data."""
    print("Distribution Analysis Calculator")
    print("=" * 50)
    print()

    # Get base sample size
    while True:
        try:
            base_input = input("Enter total sample size (or press Enter to auto-calculate): ").strip()
            base = int(base_input) if base_input else None
            break
        except ValueError:
            print("Please enter a valid number or press Enter")

    # Get categories
    print("\nEnter categories and counts (press Enter with empty category to finish):")
    categories = []
    i = 1

    while True:
        category = input(f"Category {i} name: ").strip()
        if not category:
            break

        while True:
            try:
                count = int(input(f"Count for '{category}': ").strip())
                categories.append((category, count))
                break
            except ValueError:
                print("Please enter a valid number")

        i += 1

    if not categories:
        print("No categories entered. Exiting.")
        return

    # Calculate
    try:
        results = calculate_distribution(categories, base)
        actual_base = base if base else sum(count for _, count in categories)

        # Display results
        print("\n" + "=" * 50)
        print("RESULTS")
        print("=" * 50 + "\n")

        print(generate_markdown_table(results, actual_base))

        # Show cumulative if requested
        show_cumulative = input("\nShow cumulative percentages? (y/n): ").strip().lower()
        if show_cumulative == 'y':
            cumulative_results = calculate_cumulative(results)
            print(f"\n#### Cumulative Distribution (Base={actual_base} users)\n")
            print("| Category | Count | % | Cumulative % |")
            print("|----------|-------|---|--------------|")
            for category, count, pct, cum_pct in cumulative_results:
                print(f"| **{category}** | {count} | {pct:.1f}% | {cum_pct:.1f}% |")

        # Show key findings template
        print("\n" + "=" * 50)
        print("KEY FINDINGS TEMPLATE")
        print("=" * 50 + "\n")
        print("**Key Findings**:")
        print("- ✅ **[Main insight]**: [Quantified finding with interpretation]")
        print("- ✅ **[Supporting insight]**: [Additional pattern]")
        print("- ⚠️ **[Warning/Risk]**: [Caution or challenge identified]")

    except Exception as e:
        print(f"\nError: {e}")
        sys.exit(1)


def main():
    """Main entry point."""
    if len(sys.argv) > 1:
        print("This script runs in interactive mode.")
        print(f"Usage: python {sys.argv[0]}")
        sys.exit(1)

    interactive_mode()


if __name__ == "__main__":
    main()
