# ASTRA — Round 2 final certification audit

**Certification withheld. Zero P0 defects. Three P1 requirements remain open.**

The principal ephemeris discrepancy and Perdita's nonuniform motion survive independent verification. The October recovery of S/2025 U1 remains scientifically credible, but its statistical calibration requires correction.

[Full referee report, independent measurements and reproduction details](C:/Users/djime/.gemini/antigravity/brain/fb5b07f3-5fcc-448d-8f05-45899377fdac/astra_r2_front60_evidence.md)

## 1. Reproducibility

| Test | Result |
|---|---|
| Round 1 preservation | **27/27 byte-identical** |
| Round 2 manifest | **37/37 valid**, prefix `f54422ab` |
| Cold 1T | **PASS**, rc 0, stderr 0 B, 37/37 exact |
| Cold 4T | **PASS**, rc 0, stderr 0 B, 37/37 exact |
| Full shipped verifier | **PASS**, both thread counts |
| Shipped tamper suite | **36/36 rejected**, including all eight R1 escapes |
| Independent semantic mutations | **7 rejected, 4 accepted**, including two material failures with pins enabled |

## 2. Mandatory closure assessment

| Requirement | Decision | Finding |
|---|---|---|
| P1-1 | **OPEN** | Two false scientific statements survive complete pinned verification. |
| P1-2 | **CLOSED** | All 2,854 eligible rows recovered. Maximum Horizons discrepancy of 0.08436 mas on the eleven-moon comparison. |
| P1-3 | **CLOSED** | Denominators, image multiplicities and five pointing alternatives reproduced. Minor coverage wording correction needed. |
| P1-4 | **CLOSED** | Seven-point statistics reproduced. Both kernel series end on 29 December 2028, rounding to 2029.0. |
| P1-5 | **OPEN** | Invalid controls, numerically unstable coverage selection and incorrect interpretation of JPL's physical radius. |
| P1-6 | **OPEN** | Figure 3 retains scientific parity defects. Figures 1, 2, 4 and 5 substantially pass. |

## 3. Material remaining blockers

### P1-1. The verifier still accepts false numerical claims

I independently modified and resealed two disposable copies, leaving the Python code, raw inputs, numerical results and figures unchanged.

| Substituted report value | Correct value | Full verifier |
|---|---:|---|
| Perdita uniform χ² = 2.3 | 201.3 | **PASS** |
| October Ophelia discrepancy = 2° | 170° | **PASS** |

Both survived complete 1T and 4T verification with input hashes enabled. The template and its generated report share the same erroneous substitution.

The pristine report contains the correct values.

### P1-5. The matched-control distribution is compromised

The revised target scores reproduce at **18.421 and 21.340**, with less than 1% variation for the tested sampling densities of three or more samples per integration. Forced October JPL photometry reproduces at **−3.565**.

However, the optimizer permits insufficiently covered trials to score zero and defeat eligible negative-scoring trials.

| Main search | February | October |
|---|---:|---:|
| Invalid control winners | 10/35 | 3/35 |
| Published contrast in robust scatter units | 34.82 | 25.32 |
| Corrected eligibility-only contrast | 17.65 | 19.44 |
| Maximum control score | 1.42 | 11.41 |

The maximum control scores survive this isolated correction. The published scatter contrasts do not.

The winning sector is also selected retrospectively from the global search. Consequently, its winning rank cannot establish a calibrated 1-in-36 false-alarm probability.

### New Ophelia finding

The underlying astronomical discrepancy is persuasive.

| Epoch | Offset from ura115 | Offset from ura184 |
|---|---:|---:|
| February 2025 | −0.90° | −153.16° |
| October 2025 | −1.20° | −169.82° |

Independent extraction of the cached NIRCam images supports the ura115-side source. The additional Ophelia mask correctly excludes its recovered trajectory from the U1 search.

**The October photometric statistic is numerically unstable.** Adding and subsequently cropping a zero border before convolution changes the maximum weight by only approximately \(7.1\times10^{-15}\), yet produces the following outcome.

| October Ophelia | Original | 40-pixel zero border |
|---|---:|---:|
| Usable integrations at published fit | 30/60 | 23/60 |
| Reoptimized score | 39.58 | 21.48 |
| Recovered longitude | 196.08° | 195.38° |

Tiny positive FFT residuals contaminate the percentile used to determine coverage. This requires a deterministic support definition and recalculation.

I also identified a physical interpretation error. The quoted JPL distance range of 55,308 to 58,147 km represents ring-plane deprojection. Direct subtraction of archived 75052 and 799 state vectors gives physical radii differing by up to **1,849 km** at corresponding epochs.

### P1-6. Native figure review

All five PNGs were inspected at native 1:1 resolution.

Figure 3 correctly reproduces the central scores, February separation of 55.30 mas, October separation of 8.1394 arcsec and October longitude difference of −178.62°.

Three defects remain.

- Its map uses a 30% coverage threshold against the orbital search's 50%, changing 57 of 361 October cells.
- Invalid control zeros appear as measured control points.
- The February maximum lies 42.43 mas from the cross, approximately 1.38 short-wave pixels, exceeding the caption's stated one-pixel displacement.

The Puck explanation, visit counts, direct Perdita kernel longitudes and Figure 5 label corrections pass. No authored U+2013/U+2014 violations were found.

## 4. Perdita and remaining minor items

The independent fits reproduce the requested statistics.

| Test | χ² | dof |
|---|---:|---:|
| R1 seven points, 0.7° sensitivity | 22.697 | 5 |
| R2 full rows, 0.7° sensitivity | 22.172 | 5 |
| R2 uniform motion | 201.296 | 5 |
| R2 uniform plus 1,805-day term | 5.401 | 3 |

The conditional amplitude and relative phase reproduce. The revised wording appropriately avoids claiming demonstrated resonant-angle libration.

All 14 circular period aliases, the flux-ratio disclosure, systematic-error sensitivity, Uranus XXVIII designation, CBET 5593 reference and JPL's 0.4201-day citation were verified against the available offline material.

## 5. Final calibrated Scale v1.0 verdict

| Claim | Referee classification |
|---|---|
| 1. Released ephemeris discrepancy | **A · E2 · [INFRA]** |
| 2. Perdita's nonuniform longitude | **A · E2 · [PHYS]** |
| 2b. Conditional amplitude and phase | **B · E1 · [PHYS]** |
| 3. Recovery of Uranus XXVIII | **B · E1 · [OBJ]** |

Claim 3's narrower moving-source detection has internal E2-level support. The submitted recovery claim remains E1 because the comparable-null requirement fails and the orbital identification remains conditional.

**Box 16 = EXTERNAL_PENDING**

Both original bundles remain byte-identical. The disposable directory `%TEMP%\astra_r2_front60` was deleted and independently confirmed absent. No external publication or submission occurred.

VERDICT: ASTRA_NEEDS_FIX