# Package Sorting System

A simple but production-quality implementation of a **package classification system** for Smarter Technology’s robotic automation factory.

The system determines which stack a package should be dispatched to based on **physical dimensions** and **mass**.

This project demonstrates:

- Clean business rule implementation
- Test-driven validation
- Clear documentation
- Maintainable design with configurable thresholds

---

# Problem Overview

A robotic arm must dispatch packages into the correct stack according to the following criteria.

### Bulky Package

A package is **bulky** if:

- Its **volume ≥ 1,000,000 cm³**
- OR any dimension (**width, height, length**) is **≥ 150 cm**

Volume formula:

```
volume = width × height × length
```

### Heavy Package

A package is **heavy** if:

```
mass ≥ 20 kg
```

---

# Sorting Rules

| Condition | Result |
|---|---|
| Not bulky AND not heavy | `STANDARD` |
| Bulky OR heavy | `SPECIAL` |
| Bulky AND heavy | `REJECTED` |

---

# Design Approach

The implementation follows a **rule-based classification model**:

1. Determine if the package is **bulky**
2. Determine if the package is **heavy**
3. Apply dispatch logic based on rule combinations

The design intentionally separates **classification logic** from **dispatch decision logic**, making the rules easier to maintain and extend.

---

# Repository Structure

```
package-sorter/
│
├── sorter.py
├── test_sorter.py
└── README.md
```

| File | Purpose |
|---|---|
| `sorter.py` | Core package classification logic |
| `test_sorter.py` | Unit tests using pytest |
| `README.md` | Documentation |

---

# Implementation Highlights

### Clear Business Rules

The code uses readable boolean logic:

```python
bulky = volume >= 1_000_000 or any_dimension >= 150
heavy = mass >= 20
```

This makes the rules easy to audit and modify.

### Configurable Thresholds

Thresholds are defined as constants:

```python
BULKY_VOLUME_THRESHOLD = 1_000_000
BULKY_DIMENSION_THRESHOLD = 150
HEAVY_MASS_THRESHOLD = 20
```

This improves maintainability and avoids magic numbers.

### Deterministic Output

The classification logic always returns one of:

```
STANDARD
SPECIAL
REJECTED
```

---

# Usage

Example:

```python
from sorter import sort

result = sort(50, 50, 50, 10)
print(result)
```

Output:

```
STANDARD
```

---

# Testing

Tests are implemented using **pytest**, which allows simple and expressive validation.

Run tests:

```bash
pytest
```

Example output:

```
================ test session starts =================
collected 7 items

test_sorter.py .......

================ 7 passed in 0.02s ===================
```

### Test Coverage Includes

- Standard packages
- Bulky packages (volume)
- Bulky packages (dimension)
- Heavy packages
- Rejected packages (bulky + heavy)
- Boundary conditions

---

# Edge Cases Considered

The tests verify edge conditions including:

| Case | Example |
|---|---|
| Volume exactly at threshold | 1,000,000 cm³ |
| Dimension exactly at threshold | 150 cm |
| Mass exactly at threshold | 20 kg |
| Large but light packages | bulky only |
| Small but heavy packages | heavy only |

---

# Complexity Analysis

### Time Complexity

```
O(1)
```

The function performs a constant number of operations.

### Space Complexity

```
O(1)
```

No additional memory allocation beyond local variables.

---

# Extensibility

The current design allows easy extension for additional rules.

Examples:

- fragile packages
- temperature-sensitive packages
- priority shipments

Example extension:

```
FRAGILE → special handling queue
OVERSIZED → manual processing
```

---

# Engineering Considerations

This implementation prioritizes:

- Readability
- Deterministic logic
- Simple testability
- Clear documentation

These characteristics are important in **automation systems where incorrect classification could affect physical logistics operations**.

---

# License

MIT License

---

# Author

Jason Guo