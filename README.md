# Heavy-Ion Collision Simulation & Volume-Fluctuation Analysis

A research-oriented Python project based on university coursework on **critical fluctuations in relativistic heavy-ion collisions**.

The project uses a simplified Monte Carlo toy model to isolate an important statistical effect: **event-by-event fluctuations of the collision volume can generate non-trivial higher-order cumulants even when the particle-production model itself contains no critical physics**.

The focus of this repository is not a realistic detector simulation. Its purpose is to demonstrate how geometry, event selection and centrality-bin width affect statistical observables used in heavy-ion analyses.

## Project goal

Higher-order cumulants of event-by-event multiplicity distributions are sensitive to fluctuations of the underlying system and are used in searches for the QCD critical point.

However, measured cumulants can also receive non-critical contributions. One important source is **volume fluctuations**: events grouped into the same centrality class may correspond to different collision geometries and therefore different numbers of participating nucleons.

The project studies three questions:

1. How does mixing events with different collision geometries distort multiplicity distributions?
2. How do higher-order cumulants behave in wide and narrow event classes?
3. Can event selection by `N_part` and Centrality Bin Width Correction (CBWC) suppress the trivial volume-fluctuation contribution?

## Model

The model intentionally keeps the underlying particle-production mechanism simple so that geometry-induced fluctuations can be isolated.

### Collision geometry

Two nuclei are approximated by disks with radius `R`.

The overlap area for impact parameter `b` is modeled as

`S_overlap(b) = 2R² arccos(b / 2R) - (b / 2) sqrt(4R² - b²)`.

The impact parameter is sampled with geometrical probability `P(b) ∝ b`.

The toy model maps collision geometry to an effective number of participants / binary interactions. The centrality dependence is simplified in order to study the statistical effect rather than reproduce a full Glauber model.

### Particle production

For a fixed collision volume, multiplicity is generated from independent Gaussian contributions.

For an event with effective participant count `N_part`, the total multiplicity is modeled with

`<N> = μ N_part` and `σ_N = σ sqrt(N_part)`.

The base single-source distribution is therefore non-critical and approximately Gaussian.

This is deliberate: if non-zero skewness or kurtosis appears after mixing event geometries, it can be attributed to the event-volume distribution rather than to critical dynamics inserted into the generator.

## Statistical observables

The first four cumulants are calculated as:

- `C1 = mean(N)`
- `C2 = <(N - <N>)²>`
- `C3 = <(N - <N>)³>`
- `C4 = <(N - <N>)⁴> - 3 C2²`

The analysis also studies normalized higher-order quantities related to skewness and kurtosis.

## Analysis workflow

```text
Impact parameter b
        ↓
Collision geometry / overlap
        ↓
N_part (event volume)
        ↓
Multiplicity generation
        ↓
Wide centrality class
        ↓
Volume-fluctuation contribution
        ↓
Narrow N_part classes / CBWC
        ↓
Suppressed non-critical contribution
```

## Main results

### 1. Wide event classes produce non-Gaussian multiplicity distributions

Even though multiplicity at fixed event volume is generated from a Gaussian model, combining events with different `N_part` values changes the shape of the final distribution.

The effect is caused by the mixture of different event volumes inside the same class.

### 2. Event selection by multiplicity retains substantial volume fluctuations

A narrow multiplicity interval can still contain events with a non-trivial spread in `N_part`.

This means that selecting events only by observed multiplicity does not necessarily fix the system volume.

The unequal contribution of different `N_part` values inside a class can generate skewness and higher-order cumulant contributions that are not related to critical physics.

### 3. Narrow `N_part` classes recover the underlying distribution

When the analysis is repeated for sufficiently narrow `N_part` intervals, the multiplicity distribution approaches the original Gaussian particle-production model.

In the no-critical-physics toy model, higher-order contributions become small: skewness-related terms approach zero and the fourth-order non-Gaussian contribution is strongly reduced.

This demonstrates that a substantial part of the signal observed in wide classes originates from volume mixing.

### 4. CBWC suppresses centrality-bin-width effects

Centrality Bin Width Correction is implemented by dividing a broad class into narrow sub-bins, calculating cumulants inside each sub-bin, and averaging the results with event weights.

The correction substantially reduces the contribution caused by event-volume variation inside the original wide class.

## Interpretation

The key statistical lesson is:

> **A non-zero higher-order cumulant does not automatically imply non-trivial microscopic dynamics. Event selection and fluctuations of the system volume can themselves generate higher-order structure.**

This is why centrality definition and bin-width corrections are important when interpreting fluctuation measurements in heavy-ion collisions.

The toy model is specifically designed to study this background effect; it does **not** include a QCD critical point or other critical dynamics.

## Technologies

- Python
- NumPy
- Matplotlib
- SciPy
- Monte Carlo simulation
- Statistical moments and cumulants
- Event classification
- Centrality Bin Width Correction (CBWC)

## Repository structure

```text
.
├── toy_model.py
├── toy_model2.py
├── images/
├── docs/
├── requirements.txt
└── README.md
```

## Suggested figures from the coursework

The most useful figures to expose directly in the repository are:

1. multiplicity distribution for a wide event class;
2. `N_part` distribution inside a narrow multiplicity class;
3. multiplicity distribution at fixed / narrow `N_part`;
4. comparison before and after CBWC;
5. dependence of higher-order cumulants on event-class definition.

These figures make the central result visually clear: **wide-volume mixing distorts the distribution, while narrow-volume selection and CBWC recover the non-critical baseline.**

## Limitations

- This is a deliberately simplified toy model, not a full Glauber or detector simulation.
- The mapping between impact parameter and `N_part` / `N_coll` is approximate.
- Particle production is modeled with a Gaussian baseline.
- Detector efficiency, acceptance and other experimental corrections are not included.
- The project isolates volume-fluctuation effects and should not be interpreted as a quantitative prediction for experimental data.

## Context

The work was developed as part of physics coursework on fluctuation observables in relativistic heavy-ion collisions and the search for the QCD critical point.

The broader coursework discusses the connection between cumulants and susceptibilities, experimental measurements of higher-order net-proton fluctuations, and the role of centrality / volume fluctuations in interpreting these observables.
