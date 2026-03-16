# Package Sorting System

This project implements a robotic package sorting function for Smarter Technology's automated factory.

The system determines which stack a package should be sent to based on its **dimensions** and **mass**.

---

# Problem Overview

Packages must be classified according to the following rules.

### Bulky Package

A package is **bulky** if:

- Volume ≥ **1,000,000 cm³**
- OR any dimension ≥ **150 cm**

Volume formula:
