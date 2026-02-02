#!/usr/bin/env python3
"""
Cross-Tabulation Analysis Calculator

Calculates percentages, difference multipliers, and generates markdown tables
for cross-tabulation analysis between two variables.

Usage:
    python crosstab_calc.py

Example:
    Compare how different user groups respond to a question.
"""

import sys
from typing import List, Dict, Tuple


def calculate_crosstab_percentages(data: Dict[str, Dict[str, int]],
                                   use_row_percentage: bool = True) -> Dict[str, Dict[str, Tuple[int, float]]]:
    """
    Calculate percentages for cross-tabulation.

    Args:
        data: Nested dict of {row: {column: count}}
        use_row_percentage: If True, calculate % within each row. If False, within each column.

    Returns:
        Nested dict of {row: {column: (count, percentage)}}
    """
    results = {}

    for row, columns in data.items():
        results[row] = {}
        total = sum(columns.values()) if use_row_percentage else None

        for col, count in columns.items():
            if not use_row_percentage:
                # Column percentage
                col_total = sum(data[r][col] for r in data.keys() if col in data[r])
                total = col_total

            percentage = (count / total * 100) if total > 0 else 0
            results[row][col] = (count, percentage)

    return results


def calculate_difference_multiplier(pct_group_a: float, pct_group_b: float) -> float:
    """
    Calculate how many times more likely group A is compared to group B.

    Args:
        pct_group_a: Percentage for group A
        pct_group_b: Percentage for group B

    Returns:
        Difference multiplier (group A / group B)
    """
    if pct_group_b == 0:
        return float('inf') if pct_group_a > 0 else 0
    return pct_group_a / pct_group_b


def generate_crosstab_table(results: Dict[str, Dict[str, Tuple[int, float]]],
                            row_label: str = "Row Variable",
                            show_counts: bool = True,
                            show_multiplier: bool = False,
                            baseline_col: str = None) -> str:
    """
    Generate markdown table for cross-tabulation.

    Args:
        results: Nested dict of {row: {column: (count, percentage)}}
        row_label: Label for row header
        show_counts: Whether to show counts alongside percentages
        show_multiplier: Whether to add difference multiplier column
        baseline_col: Column to use as baseline for multiplier calculation

    Returns:
        Formatted markdown table
    """
    if not results:
        return ""

    # Get column names
    first_row = next(iter(results.values()))
    columns = list(first_row.keys())

    # Header
    lines = []
    header = f"| {row_label} |"
    separator = "|" + "-" * (len(row_label) + 2) + "|"

    for col in columns:
        header += f" {col} |"
        separator += "-" * (len(col) + 2) + "|"

    if show_multiplier and baseline_col:
        header += " Difference Multiplier |"
        separator += "----------------------|"

    lines.append(header)
    lines.append(separator)

    # Rows
    for row, cols in results.items():
        row_line = f"| **{row}** |"

        baseline_pct = None
        if show_multiplier and baseline_col and baseline_col in cols:
            baseline_pct = cols[baseline_col][1]

        for col in columns:
            count, pct = cols[col]
            if show_counts:
                row_line += f" {count} ({pct:.1f}%) |"
            else:
                row_line += f" {pct:.1f}% |"

        if show_multiplier and baseline_pct is not None and baseline_pct > 0:
            # Calculate multiplier compared to baseline
            current_pct = cols[columns[0]][1]  # Use first column
            multiplier = calculate_difference_multiplier(current_pct, baseline_pct)
            row_line += f" {multiplier:.2f}x |"

        lines.append(row_line)

    return "\n".join(lines)


def interactive_mode():
    """Run interactive mode for entering cross-tab data."""
    print("Cross-Tabulation Analysis Calculator")
    print("=" * 50)
    print()

    # Get variable names
    row_var = input("Enter row variable name (e.g., 'Patrol Area'): ").strip()
    col_var = input("Enter column variable name (e.g., 'User Group'): ").strip()

    # Get column names
    print(f"\nEnter column names for '{col_var}' (press Enter with empty name to finish):")
    columns = []
    i = 1
    while True:
        col = input(f"Column {i}: ").strip()
        if not col:
            break
        columns.append(col)
        i += 1

    if len(columns) < 2:
        print("Need at least 2 columns for cross-tabulation.")
        return

    # Get row data
    print(f"\nEnter rows for '{row_var}' (press Enter with empty name to finish):")
    data = {}
    i = 1

    while True:
        row = input(f"\nRow {i} name: ").strip()
        if not row:
            break

        data[row] = {}
        for col in columns:
            while True:
                try:
                    count = int(input(f"  Count for '{row}' × '{col}': ").strip())
                    data[row][col] = count
                    break
                except ValueError:
                    print("  Please enter a valid number")

        i += 1

    if not data:
        print("No data entered. Exiting.")
        return

    # Calculate
    print("\nCalculating percentages within each row...")
    results = calculate_crosstab_percentages(data, use_row_percentage=True)

    # Display results
    print("\n" + "=" * 50)
    print("RESULTS")
    print("=" * 50 + "\n")

    print(f"#### {row_var} × {col_var} Cross-Tabulation\n")
    print(generate_crosstab_table(results, row_var, show_counts=True))

    # Offer difference multiplier calculation
    if len(columns) == 2:
        print("\n" + "=" * 50)
        print("DIFFERENCE MULTIPLIER")
        print("=" * 50 + "\n")

        print(f"| {row_var} | {columns[0]} | {columns[1]} | Multiplier |")
        print("|" + "-" * (len(row_var) + 2) + "|" + "-" * (len(columns[0]) + 2) + "|" + "-" * (len(columns[1]) + 2) + "|-----------|")

        for row in data.keys():
            pct_a = results[row][columns[0]][1]
            pct_b = results[row][columns[1]][1]
            multiplier = calculate_difference_multiplier(pct_a, pct_b)

            mult_str = f"{multiplier:.2f}x" if multiplier != float('inf') else "∞"
            print(f"| **{row}** | {pct_a:.1f}% | {pct_b:.1f}% | {mult_str} |")

    # Show insights template
    print("\n" + "=" * 50)
    print("KEY INSIGHTS TEMPLATE")
    print("=" * 50 + "\n")
    print("**Key Insights**:")
    print("1. **[Primary pattern]**: [Quantified observation with interpretation]")
    print("2. **[Secondary pattern]**: [Additional finding]")
    print("3. **[Surprising finding]**: [Counterintuitive result]")


def main():
    """Main entry point."""
    if len(sys.argv) > 1:
        print("This script runs in interactive mode.")
        print(f"Usage: python {sys.argv[0]}")
        sys.exit(1)

    interactive_mode()


if __name__ == "__main__":
    main()
