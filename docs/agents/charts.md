# Dashboard Chart Implementation Standards

This document defines the technical standards and logic for all charts implemented in the RTI Dashboard (Chaeks Reader Performance Dashboard). Adherence to these rules is mandatory for maintaining visual consistency and pedagogical accuracy.

## 1. Y-Axis Scaling Rules

All charts must follow the **"Exactly one step above"** rule:
- The y-axis maximum must be exactly one interval (step) above the interval that contains the highest data value.
- This ensures a clean "top margin" even when data points hit the top boundary of an interval.
- **Example (Step=200)**: 
  - Max data = 900. Interval = [800, 1000]. Axis Max = **1200**.
  - Max data = 2034. Interval = [2000, 2200]. Axis Max = **2400**.
- **Example (Step=1)**:
  - Max data = 8. Interval = [7, 8]. Axis Max = **9**.

## 2. Zero-Level Visibility & Trend Lines

To maintain professional aesthetics and prevent visual confusion:
- **No Negative Values**: All performance metrics (books, words, grammar) start at zero. Scaling must never go below zero.
- **Trend Line Clamping**: Mathematical trend lines (linear regression) must be clamped to `0` at the minimum in the code (e.g., `Math.max(0, value)`). 
- **Visual Compliance**: Trend lines must **never** pierce the x-axis or be drawn below it, especially when data is zero or near-zero.

## 2. Dynamic Interval (Step) Selection

Step sizes should not be hardcoded to arbitrary numbers. Instead, they must be selected from the **Natural Step Sequence**:
`[1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000]`

### Logic in `getSmartAxisScale(datasets, isStacked)`
1.  **Ideal Step Calculation**: Divide the global maximum value by 5 (targeting ~5 horizontal grid lines).
2.  **Step Choice**: Select the smallest step from the natural sequence that is greater than or equal to the ideal step.

## 3. X-Axis Timeline Standards

To ensure charts provide a predictable and up-to-date historical view:
- **Ends on "Today"**: All historical trend charts (Reading Activity, Books, Words, Grammar) must end exactly on the current date (**Today**).
- **Timeline Continuity**: The x-axis must be treated as a continuous timeline. Even if there is no data for recent days, those days must be included in the x-axis with a value of `0`.
- **No Future Padding**: Unless explicitly requested for projections, the x-axis must not extend beyond the current date (no "visual breathing room" padding on the right side).
- **Grain Behavior**:
    - **Day**: The last label must be today's date (YYYY-MM-DD). If data ends on 2026-02-10 and today is 2026-02-13, the labels for 2/11, 2/12, and 2/13 must be added with 0 values.
    - **Week/Month**: The current week or month bucket must be the final bucket on the x-axis.

## 3. Dataset Handling

### Stacked Charts (e.g., Weekly Intensity)
- **Bar Summation**: Only datasets with `type: 'bar'` (or default bars) are summed point-by-point to find the stack max.
- **Line Exclusion**: Datasets with `type: 'line'` (averages, trends) are **not** added to the stack sum. However, their individual maximum is checked against the stack maximum to ensure the axis scale accommodates the highest point of either the bars or the line.

### Trend/Line Charts
- For **Lifetime Progress**, the y-axis calculation only considers data within the **currently visible range** (default_range) to prevent far-future projections from compressing current progress view.

## 4. Implementation Reference

The centralized logic resides in `rti_dashboard_template.html` under the function `getSmartAxisScale`.

```javascript
function getSmartAxisScale(datasets, isStacked = false) {
    // 1. Normalize and find global maxVal (handling stacking)
    // 2. Select stepSize from naturalSteps [1, 2, 5, 10, ... ]
    // 3. Calculate max = ((maxVal / stepSize) + 2) * stepSize if not divisible
}
```

## 5. Maintenance Checklist
- [ ] No `grace: '20%'` or similar padding options allowed.
- [ ] `beginAtZero: true` must be set for all performance charts.
- [ ] Always call `getSmartAxisScale` to set both `scales.y.max` and `scales.y.ticks.stepSize`.
