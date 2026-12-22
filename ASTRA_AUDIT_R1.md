# ASTRA — Round 1 independent P2 audit

**Wave 8 · Front 60 · 22 December 2026**

**Decision: NEEDS FIX.** The principal ephemeris discrepancy survives independent verification. Perdita's departure from uniform motion also survives. The October recovery of S/2025 U1 has convincing supporting evidence in the original JWST images.

However, I found material defects in the statistical calibration, sample accounting, scientific verifier coverage and figure parity. These prevent P2 certification in its current form.

| Severity | Result |
|---|---:|
| P0 — fatal scientific invalidation | **0** |
| P1 — mandatory corrections | **6** |
| Cold reproducibility | PASS |
| Independent NAIF and Horizons verification | PASS |
| Live Gate V0 | PASS with priority restrictions |
| Native visual QA | FAIL |
| External validation | PENDING |

## 1. Calibrated classification

Applying `DISCOVERY_CLASSIFICATION_SCALE.md` v1.0, including its weakest-component rule for compound claims.

| Claim | Submitted | Independent grade | Decision |
|---|---|---|---|
| 1. Quantified post-2024 kernel errors | `A · E2 · [INFRA]` | **`A · E2 · [INFRA]`** | Retain with corrected sample accounting |
| 2. Perdita's nonuniform motion and missing multiyear term | `A · E2 · [PHYS]` | **`A · E2 · [PHYS]`** | Retain with narrower physical wording |
| 2b. Conditional amplitude and phase | `B · E1 · [PHYS]` | **`B · E1 · [PHYS]`** | Retain |
| 3. October recovery, quoted significance and JPL nondetection | `B · E2 · [OBJ]` | **`B · E1 · [OBJ]`** | Downgrade pending matched controls |

The narrower observation of a moving source consistent with S/2025 U1 is substantially stronger than E1. The complete submitted Claim 3 includes a significance interpretation and forced-photometry comparison that the bundle cannot independently establish.

**Box 16 = EXTERNAL_PENDING**

The independent certification requirement also remains unsatisfied.

---

# 2. Cold reproducibility and adversarial verification

I inspected the complete bundle, including the four scripts, both Markdown documents, manifest, numerical inputs, results and all five figures.

The original contains **27 physical files**, comprising 26 manifest entries and the manifest itself.

### Cold replay

Bare Python 3.12.0, with bytecode disabled, both requested warning classes promoted to errors, and HTTP/HTTPS proxy isolation through `127.0.0.1:9`.

| Test | Result |
|---|---|
| `verify_bundle.py` | PASS |
| Independent 1-thread replay | Byte exact |
| Independent 4-thread replay | Byte exact |
| Runtime and deprecation warning checks | PASS |
| Replay stderr | 0 bytes |
| Official `tamper_suite.py` | **9/9 rejected** |
| Regenerated figures | **5/5 byte identical** |

Reproduced `results.json` SHA-256:

```text
d5be5b7da66b738c4a56062bdce4a3a8944a2179cacf84c1cb33582543617107
```

The offline replay exercises no identified network-dependent computation. Proxy isolation was used as requested, without an operating-system firewall.

### P1-1 — The verifier accepts scientifically inconsistent resealed bundles

I ran ten additional semantic mutations, each on a disposable copy with a regenerated manifest.

| Mutation | Verifier result |
|---|---|
| Change Perdita's 2025 seam displacement to 20,000 km | **Accepted** |
| Remove all numerical observations from both Horizons text tables | **Accepted** |
| Zero the finite pixels of archived frame `im1` | **Accepted** |
| Change the decisive prior-art statement to say 2026 was tested | **Accepted** |
| Change the report's 109 mas result to 999 mas | **Accepted** |
| Zero 352 of the 353 October control numerators, preserving their maximum | **Accepted** |
| Zero the October target's stored phase numerator | **Accepted** |
| Change a kernel record's center from 7 to 799 | **Accepted** |
| Alter controls including the maximum | Rejected |
| Change the stored October JPL score to +12 | Rejected |

**Eight of ten independent semantic mutations passed.**

This establishes the distinction between deterministic numerical replay and scientific validation. The current verifier provides useful integrity checking, but several scientific assertions remain disconnected from the replay.

**Required correction:** derive and validate the Horizons observations, seam tests, complete control distributions, figure inputs and claim-level numerical summaries. Check kernel centers explicitly. The frozen-orbit hash also establishes file identity without independently establishing when the freeze occurred.

---

# 3. Live Gate V0 and priority

I refreshed the public searches through approximately 01:00 UTC on 22 December 2026.

### SkyDex

- [Live main snapshot `99e147ee`](https://github.com/macrogrants/skydex/tree/99e147eedb8fc25fd0fed75c77aa3e48f19f2514)
- 25,260 repository files inventoried, including 5,365 CSV and 534 PSV files.
- All **24 open PRs** checked, including the additional PR opened during this audit.
- Relevant catalog references and Uranian satellite searches inspected.

I found incidental references to the satellites and kernels, including existing outer-satellite work. No competing publication of these specific inner-moon residuals or October recovery was located.

### Claim 1 — Prior art established

Perelman's [Zenodo record](https://doi.org/10.5281/zenodo.24730281), dated 1 December 2026, has substantial priority.

The [actual report, page 10](https://zenodo.org/records/24730282/files/01_report.pdf), states verbatim:

> Post-2023 positions untested: The 2025 JWST control failed and 2026 was not tested.

Its scope includes the anomalous J2, Voyager discrepancies and 2023 JWST comparisons involving Puck, Juliet and Rosalind. The older comparison solution for Puck was URA182, whereas Juliet and Rosalind used URA115.

There is further relevant prior art:

- [Eos, 25 November 2025](https://eos.org/articles/uranuss-small-moons-are-dark-red-and-water-poor) already described unexpected positions for Perdita and Cupid against earlier predictions.
- [Brozović et al., DPS 2026, presentation 105.01](https://baas.aas.org/pub/2026n7i105p01) reports numerical orbit solutions for all fourteen inner satellites using observations through 2025.

**Surviving novelty:** the specific quantitative comparison of the released URA184 and URA115 kernels against the sampled 2025 and 2026 NIRCam observations.

The original kernel defect and its abnormal J2 already have priority elsewhere.

### Claims 2 and 2b — Resonance already known

Relevant literature includes [French et al. 2017](https://www.rfrench.org/static/papers/DPS2017-poster.pdf), [Ćuk et al. 2022](https://arxiv.org/abs/2205.14272) and [Xavier et al. 2026](https://arxiv.org/abs/2608.16078).

The Belinda–Perdita resonance and a roughly five-year timescale have established precedent.

The defensible contribution is the JWST measurement of nonuniform longitude evolution, its comparison with the two public kernels and the conditional phase displacement.

### Claim 3 — Recovery priority remains plausible

[CBET 5593](http://www.cbat.eps.harvard.edu/iau/cbet/005500/CBET005593.txt) establishes the discovery observations on 2 February 2025, including ten positions, a radius of 56,250 ± 250 km and a preliminary period of 0.402 days.

[MPEC 2026-F170](https://minorplanetcenter.net/mpec/K26/K26FH0.html) establishes the permanent designation **Uranus XXVIII**.

I searched the accessible circulars, arXiv, Zenodo, OpenAlex, SkyDex and designation variants. The MPC observation queries returned empty responses under several identifiers. Those responses do not establish that no other astrometry exists.

Program [JWST 9482](https://www.stsci.edu/jwst-program-info/download/jwst/pdf/9482/) and the DPS orbital work make existing unpublished or separately communicated follow-up particularly plausible.

**No exact competing publication of the 7 October 2025 recovery was located.** A first-ever recovery claim would exceed the evidence.

---

# 4. Independent NAIF and JPL Horizons verification

I retrieved the original NAIF SPK records by byte range, reconstructed the required coefficient segments in scratch space and evaluated them independently with CSPICE N0067.

The relevant primary documents are [URA115](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/satellites/a_old_versions/ura115.cmt), [URA184 part 1](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/satellites/ura184_part-1.cmt) and [URA184 part 2](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/satellites/ura184_part-2.cmt).

### Kernel validation

| Test | Independent result |
|---|---:|
| URA115 archived states checked | 6,468 |
| URA184 archived states checked | 7,056 |
| Total states | **13,524** |
| Largest position disagreement | **0.086 m** |
| Maximum long-baseline table disagreement | <1 m |

The URA184 inner-satellite integration metadata indeed contains:

```text
J702 = 4.035987277058390E-03
```

Its discrepancy relative to the conventional Uranian J2 is approximately 15%.

I also queried [JPL Horizons](https://ssd.jpl.nasa.gov/horizons/app.html#/) independently using spacecraft observer `500@-170`.

For each requested satellite, including `75052`, I checked 381 epochs covering the archived integration times and supplementary exposure midpoints across the requested 2023–2026 dates.

| Satellite | Maximum Horizons versus planet-centered SPICE disagreement |
|---|---:|
| Perdita | 1.21 mas |
| Cupid | 1.11 mas |
| Mab | 1.30 mas |
| Rosalind | 1.09 mas |
| Belinda | 1.15 mas |
| Puck | 1.29 mas |
| S/2025 U1 | 1.01 mas |

Horizons identified `ura184_merged` as the satellite source.

The bundle uses kernel center 7, the Uranian system barycenter. Transforming to planet center 799 improves agreement. Even the barycentric discrepancy remains below 3.7 mas in these checks.

**The large observational residuals are genuine discrepancies with the released ephemeris.** A kernel-byte reading mistake cannot explain them.

### 2025.0 seam

I evaluated both sides of ET 788961600 for all fourteen inner satellites.

- Motion-corrected positional mismatch at the seam was approximately 1 mm or less.
- The independently fitted angular rates on adjacent 30-day intervals differed by less than 0.001° per day.
- The reported 15–22 km seam displacement corresponds almost entirely to ordinary motion over the two-second comparison interval.

**Seam discontinuity rejected.**

The report's physical conclusion survives. Its description of a 20 km join should be corrected to distinguish elapsed motion from discontinuity.

---

# 5. Astrometric reproduction and independent pixel measurements

## Claim 1 reproduced

The following values use independently evaluated SPICE states, retaining the bundle's statistical selection for direct comparison.

| Epoch | URA184 | URA115 |
|---|---:|---:|
| 2 February 2025 | **109.25 mas** | **42.85 mas** |
| 7 October 2025 | **162.15 mas** | **48.56 mas** |
| 8 October 2026 A subarray | **475.8 mas** | **13.98 mas** |
| 8 October 2026 A full frame | **387.4 mas** | **52.49 mas** |

All four headline comparisons reproduce.

### P1-2 — Incomplete sample accounting

`REPORT.md:32` and `scripts/analyze.py:30-34,52,65`

The reported initial accounting is correct:

```text
3,110 centroids
  256 rejected by the neighbour criterion
2,854 retained
```

A second exclusion occurs inside the kernel calculation.

| Epoch | Retained centroids | Actually compared with kernels | Additional exclusions |
|---|---:|---:|---:|
| February 2025 | 1,966 | 1,380 | 586 |
| October 2025 | 888 | 776 | 112 |
| **Total** | **2,854** | **2,156** | **698** |

The archived kernel interpolation grids lose early emission epochs after application of light time.

The closure assertion in the script is algebraically tautological and cannot detect this.

I independently restored the missing coverage using the NAIF states.

| Epoch | Full-coverage URA184 | Full-coverage URA115 |
|---|---:|---:|
| February 2025 | 108.85 mas | 43.27 mas |
| October 2025 | 158.67 mas | 53.68 mas |

The scientific result survives comfortably. The publication must disclose the true denominator or regenerate the kernel grids and update all affected quantities.

### 2026 pixel verification

I independently inspected `frames_2026A.npz`, the 99 holdout stamps and the corresponding public [MAST](https://mast.stsci.edu/portal/Mashup/Clients/Mast/Portal.html) products.

Direct detector-coordinate checks include:

| Moon | Distance to URA115 prediction | Distance to URA184 prediction |
|---|---:|---:|
| Rosalind | 1.47 px | 15.58 px |
| Cupid | 1.28 px | 24.77 px |
| Mab | 1.37 px | 15.66 px |
| Perdita, independent frames | 5.2–5.4 px | 60.8–62.1 px |

Alternative trailing-source centroid measurements also support the large discrepancy.

| Visit | Independent URA184 median | Independent URA115 median |
|---|---:|---:|
| A subarray | 476 mas | 8 mas |
| A full frame | 469 mas | 19 mas |

The full-frame result is particularly sensitive to Puck's double-ridged image and the fitted pointing offset.

A leave-one-moon-out pointing solution gives approximately 564 versus 19 mas and 672 versus 73 mas, respectively. The direction of the result remains unchanged.

For Perdita independently:

- October 2025 — approximately **1.148″** against URA184.
- October 2026 A subarray — approximately **1.865″**.
- October 2026 A full frame — approximately **1.909″**.

### P1-3 — Holdout selection and positional uncertainty

The nominal 2026 medians contain five and three contributing moons after excluding Perdita. The report lists six and four measured moons without distinguishing those denominators sufficiently.

Additional issues:

- Four A-subarray positions use two images each, contradicting the one-image-per-position statement.
- The componentwise median pointing correction can force Puck's residual to zero.
- Independent inspection of the excluded B subarray finds a marginal Puck response amid severe background contamination. Its absolute absence is unproven.
- The accepted epochs and detection rules changed after inspection.

Report both fitted-offset and independent-offset sensitivity results. State the actual image multiplicities and distinguish excluded coverage from nondetection.

### Bright-moon lag

The archived longitude residuals reproduce.

| Moon | February 2025 | October 2025 |
|---|---:|---:|
| Puck | −0.438° | −0.571° |
| Portia | −0.624° | −0.658° |
| Mab | +0.081° | +0.017° |

My independent short-wave image extraction finds approximate timing-equivalent displacements of −80 and −100 seconds for Puck, −70 and −80 seconds for Portia, and +20 and −10 seconds for Mab.

All 160 short-wave integration midpoints agree with the FITS timing metadata to better than 0.001 s.

The lag is real in the measurements. Its proposed brightness-dependent origin remains a hypothesis. A uniform timestamp correction cannot explain all the observations.

---

# 6. Perdita dynamics

## Claim 2 independently reproduced

Independent weighted least squares on the seven archived longitude measurements gives:

| Model | χ² | Degrees of freedom |
|---|---:|---:|
| Constant angular rate | **204.965** | 5 |
| Quadratic longitude evolution | 32.381 | 4 |
| Constant rate plus 1805-day sinusoid | **4.178** | 3 |

An additional independent deprojection of the measured sky positions, using the full available 2025 centroid coverage, gives **214.95 → 5.69**.

The conclusion survives reconstruction without using the fitted URA115 longitude residuals as the observational baseline.

A search for alternative integer-revolution solutions over ±6° per day did not rescue uniform motion.

### P1-4 — The published inflated-error statistic is stale

`REPORT.md:79`

The reported χ² = 18.8 for four degrees of freedom reproduces when the first September 2023 point is omitted.

It belongs to the earlier six-point analysis.

| Treatment | χ² | dof |
|---|---:|---:|
| Earlier six-point selection, 0.7° errors | 18.807 | 4 |
| **Current seven-point selection, 0.7° errors** | **22.697** | **5** |
| Formal errors plus 0.7° in quadrature | 20.383 | 5 |
| Five date-averaged measurements, 0.7° errors | 17.305 | 3 |

For the current seven-point selection, the formal tail probability is approximately **0.000386** under the assumed independent Gaussian error model.

The rejection survives. The 0.7° assumption also needs to be described as a sensitivity experiment. Larger discrepancies exist for Cressida and Desdemona, although their physical and instrumental contributions remain unresolved.

## Claim 2b — Amplitude, phase and period ambiguity

At a fixed period of 1805 days:

| Parameter | Independent result |
|---|---:|
| JWST amplitude | 3.660° |
| Formal amplitude uncertainty | 0.474° |
| JWST phase | 99.63° |
| URA115 phase | 41.72° |
| Relative phase displacement | **+57.91°** |
| Formal phase uncertainty | 5.35° |

The submitted 3.6° and 58° values reproduce.

The free-period scan is important:

| Period | χ² | Fitted amplitude |
|---:|---:|---:|
| 1,100 d | 2.62 | 1.97° |
| 1,246 d | **0.74** | 2.13° |
| 1,805 d | 4.18 | 3.66° |
| 2,500 d | 6.77 | 7.46° |
| 4,000 d | 8.60 | 25.43° |

The seven points do not independently determine the period. The longest-period solutions require dramatically different amplitudes and are progressively less satisfactory.

### Unused February 2023 point

Independent matched-filter extraction recovers:

- Peak score **4.2025**.
- Longitude displacement **−3.91 ± 0.28°** relative to URA115.
- Uniform-motion prediction approximately +1.89°.
- Fixed-period prediction approximately −3.25°.

Including this point shifts the preferred period toward 1,854 days. It severely penalizes 1,200-day solutions and disfavors shorter periods around 1,400 days.

This is useful conditional evidence. Its post-selection prevents treating it as a blind confirmation or establishing a hard 1,500-day lower limit.

### Direct dynamical kernel check

Using 5,909 independently evaluated samples per kernel across approximately 2000–2028:

| Quantity | URA115 | URA184 |
|---|---:|---:|
| Mean angular rate | 564.24652°/d | 564.25802°/d |
| RMS about uniform motion | 2.985° | 0.394° |
| 1805-day amplitude | 4.272° | 0.000125° |

URA115's independently optimized dominant period is approximately **1802.9 days**.

This confirms the absence of a comparable multiyear component in URA184. The kernel still has shorter-timescale nonuniform motion.

The archived file `perdita_kernels_2000_2028.json` needs correction. Its URA184 series stops at JD 2460635, before the 2025 seam. Its URA115 series also ends before 2028.

Finally, fitting Perdita's inertial longitude does not establish libration of the actual resonant argument

\[
\phi=44\lambda_{\rm Perdita}-43\lambda_{\rm Belinda}
-\varpi_{\rm Perdita}.
\]

The report should preserve the distinction between the observed longitude variation and its dynamical interpretation.

---

# 7. S/2025 U1 recovery

## Independent reproduction from archived windows

| Quantity | February 2025 | October 2025 |
|---|---:|---:|
| Fitted radius | 56,208.3 km | 56,343.1 km |
| Fitted longitude | 57.6183° | 71.6293° |
| Reproduced filter score | **21.6168** | **24.0730** |
| Other longitude controls | 353 | 353 |
| Highest control | 1.179 | 5.245 |
| Median control | −5.412 | −2.915 |
| Control standard deviation | 2.273 | 2.391 |

The fitted scores reproduce closely. The control distributions are visibly inconsistent with standardized unit Gaussian noise.

### P1-5 — The quoted significance and JPL comparator are inadequately calibrated

`scripts/analyze.py:176-195`

The archived windows contain derived matched-filter numerator and denominator maps. Several samples along a trail are taken from the **same integration** and combined without their covariance.

I held the fitted orbit and input images fixed and changed only the number of within-integration samples.

| Samples per integration | February score | October score |
|---:|---:|---:|
| 1 | 15.62 | 17.49 |
| 3, submitted method | **21.62** | **24.07** |
| 5 | 26.64 | 29.97 |

That dependence demonstrates an uncalibrated normalization.

The target also undergoes continuous fitting while the archived control longitudes are fixed, aggregated evaluations. The resulting 0/353 exceedances cannot establish the global false-alarm probability.

There is a separate comparator problem.

- February's stored JPL score of 5.526 reproduces with one midpoint sample.
- Applying the target's three-sample procedure to the JPL track gives **7.528**.
- October's independently confirmed JPL separation is **8.139″**.
- Exactly **0/60** October JPL positions fall inside the archived target windows.
- The quoted −2.585 value is imported from `2025-10_jplsn`, without numerical recomputation from the relevant pixels.

**I cannot certify the −2.6σ measurement from this bundle.**

The remedy is to preserve independent JPL and control image windows, construct a properly normalized trailed PSF estimator, and apply identical masking, fitting, phase and radius searches to both target and controls.

## Independent original-image recovery

I obtained public MAST integration-level data and performed an alternative reduction using temporal background subtraction, independent registration, spatial filtering and robust control scoring.

For the October F150W2 sequence:

| Test | Result |
|---|---:|
| Positive individual integrations | **53/60** |
| Positive exposure groups | 5/6 |
| First half | Positive |
| Second half | Positive |
| Robust target-track score | 2.100 |
| JPL-track score | 0.033 |
| Reversed-track score | −0.070 |
| Fixed-sky score | 0.060 |

These are independent diagnostic scores, without Gaussian significance units.

A broader search over radii from 54,000 to 58,500 km and all orbital longitudes initially found stronger tracks associated with Bianca.

After masking known moons and requiring sufficient unmasked integration coverage:

| Epoch | Winning radius | Longitude relative to submitted fit | Winning score | Best distant control |
|---|---:|---:|---:|---:|
| February | 56,325 km | 0.00° | 2.677 | 1.323 |
| October | 56,400 km | −0.25° | 2.337 | 1.278 |

This is strong supporting evidence for the moving source.

The October F322W2 data give a weaker independent result, with positive responses in all six exposure groups but stronger competing locations. The submitted long-wave score is also unusually sensitive to its fourth exposure.

### Contamination assessment

| Potential contaminant | Independent finding |
|---|---|
| Known inner satellite | Nearest measured centroid approximately 1.01″ away, Cupid |
| Cordelia | Predicted separation at least 1.71″ |
| Ophelia | Predicted separation at least 4.00″ |
| Epsilon ring | Estimated projected clearance at least 0.33″ |
| Background star | Approximately 21.24″ inertial displacement across the sequence |
| Stationary diffraction structure | Approximately 137° detector-position-angle sweep |

The ring geometry was checked against the [PDS Uranian ring data](https://pds-rings.seti.org/uranus/uranus_rings_table.html).

A known-moon crossover, stationary star or single fixed diffraction spike is an implausible explanation for the complete track. Residual ring structure or transient contamination cannot be excluded absolutely.

**Scientific assessment:** the October recovery is credible. Its significance requires recalibration, and the orbital identity remains conditional on the short-arc linkage.

## Radius and period aliases

The combined circular-equatorial radius reproduces at approximately:

\[
a_{\rm circ}=56\,300.6\pm107.1\ {\rm km}.
\]

The uncertainty relies on an assumed independent 120 km systematic floor. The bundle does not establish that floor empirically.

[JPL's mean-element table](https://ssd.jpl.nasa.gov/sats/elem/) gives 57,844 km and eccentricity 0.039. The live kernel's instantaneous orbital distance ranges approximately from 55,563 to 58,988 km during the examined sequences.

The circular fitted radius therefore cannot directly establish a discrepancy in semimajor axis.

The light-time-corrected interval is 247.1970 days. The circular aliases satisfy

\[
P_k=\frac{247.1970}{k+14.011/360}.
\]

The nine preferred periods are:

| Revolutions | Period, days |
|---:|---:|
| 609 | 0.40588 |
| 610 | 0.40522 |
| 611 | 0.40455 |
| 612 | 0.40389 |
| 613 | 0.40323 |
| 614 | 0.40258 |
| 615 | 0.40192 |
| 616 | 0.40127 |
| 617 | 0.40062 |

The spacing of approximately 0.00066 days is correct.

The full JSON actually contains **14** aliases within its adopted four-sigma radius criterion, spanning approximately 0.39932–0.40789 days.

The nine central aliases are a conditional subset. Their weights should not be presented as independently calibrated orbital probabilities.

---

# 8. Native 1:1 visual QA

All five PNGs were inspected at native resolution and independently regenerated.

### P1-6 — Scientific and graphical parity

| Figure | Result | Finding |
|---|---|---|
| Fig. 1 | Minor correction | Puck's coincident predictions reflect the fitted offset. Explain this in the caption. |
| Fig. 2 | Minor correction | Near-coincident observation dates overlap visually. Distinguish the separate visits and effective sample sizes. |
| Fig. 3 | **FAIL** | Incorrect JPL annotation in February, hardcoded October longitude and inconsistent sampling between the image map and the quoted score. |
| Fig. 4 | **FAIL** | URA184's plotted longitudes are reconstructed from local timing residuals and model-specific offsets. Direct kernel differences disagree by up to 1.12°. |
| Fig. 5 | **FAIL** | Juliet and Portia overlap in the right panel. The left-panel Rosalind marker is clipped at the lower boundary. |

Specific numerical discrepancies:

- Figure 3's February JPL annotation implies identical positions. The median separation is approximately **55.7 mas**.
- The October JPL line is hardcoded at +179°. Direct equatorial projection gives approximately **−178.6°**. The JPL track also has different radial and dynamical behavior.
- Figure 4's A-subarray URA184 point is plotted near 15.33°. Direct evaluation on the adopted longitude reference gives approximately **16.45°**.

Regenerate Figure 3 from matched estimators and actual Horizons positions. Regenerate Figure 4 directly from the kernel longitudes on a common reference.

No literal U+2013 or U+2014 violations were found in the authored text, scripts or figure labels. Four escaped en dashes occur in externally sourced bibliography titles inside the Gate V0 JSON.

---

# 9. Mandatory Round 2 closure

| ID | Priority | Required action |
|---|---|---|
| P1-1 | Mandatory | Connect scientific assertions, raw Horizons tables, seam checks and full control distributions to the verifier. |
| P1-2 | Mandatory | Restore or explicitly account for all 698 additional kernel-coverage exclusions. |
| P1-3 | Mandatory | Correct holdout denominators, image multiplicities, selection disclosures and pointing sensitivity. |
| P1-4 | Mandatory | Replace the obsolete six-point χ² statistic, extend the archived kernel series and narrow the libration interpretation. |
| P1-5 | Mandatory | Recalibrate U1's detection statistic and recompute forced JPL photometry and matched optimized controls from suitable archived inputs. |
| P1-6 | Mandatory | Correct Figures 3–5 and establish numerical parity between figures, report and results. |

### Minor items

- Cite the official source for the JPL period of 0.4201 days. The archived Horizons header prints 0.4210.
- Add the permanent Uranus XXVIII designation and direct CBET reference.
- Explain the systematic uncertainty underlying the combined radius.
- Disclose the approximately 1.47-fold October-to-February stored flux difference.
- Preserve the broader alias list and the distinction between circular and eccentric orbital solutions.
- Describe the 0.7° error experiment as a sensitivity test.
- Refresh the bundled Gate V0 snapshot and record the actual search limitations.

## Final referee determination

**No P0 fatal defect was found.** Claim 1's principal empirical result is independently substantiated. Claim 2's nonuniformity is robust. Claim 2b is appropriately conditional. Claim 3 contains a convincing moving-source detection whose stated statistical interpretation exceeds the available reproducible evidence.

The six P1 items are sufficient to withhold certification. The scientific work merits a corrected second round.

### Integrity and cleanup

- Original bundle files modified: **0/27**.
- Final manifest mismatches: **0/26**.
- Temporary workspace deleted and independently confirmed absent.
- External submissions, emails and publication actions: **zero**.
- **Box 16 = EXTERNAL_PENDING**.

VERDICT: ASTRA_NEEDS_FIX