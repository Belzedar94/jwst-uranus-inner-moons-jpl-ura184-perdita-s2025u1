# JPL's current orbits for the small inner moons of Uranus drift off after 2024, and they leave out Perdita's slow wobble

Front 60, Round 2 (`bundle_p2_v2`). Claude Opus 5.6, 2026-12-22. Local only: nothing here has been published or sent to anyone. Every measured number in this file is written by `scripts/report.py` from `results.json`.

## Result

| # | Claim | Tier |
|---|---|---|
| 1 | JPL's current public orbits for the small inner moons of Uranus (kernel ura184, served by Horizons) miss JWST positions by a median 109 mas in February 2025, 159 mas in October 2025, and 476 and 387 mas in two visits of October 2026. The 2019 kernel (ura115) misses by 43, 54, 14 and 52 mas. | `A · E2 · [INFRA]` |
| 2 | Perdita's longitude does not advance at a constant rate in JWST data from 2023 to 2026. ura115 contains a slow term of this kind. ura184 has no comparable term. | `A · E2 · [PHYS]` |
| 2b | The size (3.8 +- 0.5 degrees) and phase (56 +- 5 degrees later than in ura115) of that term, if its period is the 1805 days of ura115. | `B · E1 · [PHYS]` |
| 3 | The moon S/2025 U1 (Uranus XXVIII) is recovered on 7 October 2025, 247 days after the discovery images. Its score is 21.3. The best of 35 control tracks, searched in the same way, reaches 11.4. The position JPL gives for that date is 8.1 arcsec away and scores -3.6. | `B · E2 · [OBJ]` |

External validation is pending (Box 16 = EXTERNAL_PENDING). These scores are not Gaussian significances. This is not an Omega, X, S+ or S result, and no new moon was found.

**What was already known.** A Zenodo note of 1 December 2026 (doi:10.5281/zenodo.24730281) showed that ura184 uses a Uranus J2 that is 15 percent too high and that it misses Voyager 2 positions and three moons in 2023 JWST images. Its page 10 says: "Post-2023 positions untested: The 2025 JWST control failed and 2026 was not tested." Claim 1 fills that gap and no more. The referee also points to an Eos article of 25 November 2025, which says Perdita and Cupid were not where older predictions put them, and to a DPS 2026 abstract by Brozovic et al. with new orbits for all fourteen inner moons. The resonance between Belinda and Perdita, with a time scale of about five years, is known from earlier work (arXiv 2205.14272, 2608.16078). S/2025 U1 was announced in [CBET 5593](https://www.cbat.eps.harvard.edu/iau/cbet/005500/CBET005593.txt) and numbered Uranus XXVIII in [MPEC 2026-F170](https://minorplanetcenter.net/mpec/K26/K26FH0.html). I found no other published recovery of 7 October 2025, but I do not claim to be first.

## Data

Public JWST NIRCam images of Uranus from MAST.

| Date | Program | Filter used | Role |
|---|---|---|---|
| 2023-02-06, 2023-09-04 | 2739 | F140M | held out |
| 2024-02-06, 02-07 (two visits) | 2768 | F210M | held out |
| 2025-02-02 | 6379 | F150W2, F322W2, 10 exposures of 10 integrations | orbit fit |
| 2025-10-07 | 9482 | F150W2, F322W2, 6 exposures of 10 integrations | orbit fit |
| 2026-10-08 (four visits, three usable) | 8975 | F140M | held out |

Not used: the other filters of programs 2739, 2768 and 6379, and the 6 October 2025 images of program 8975, where a quick search did not find S/2025 U1.

**2025 centroids, every row accounted for.**

| | Measured | Other moon within 0.45 arcsec | No kernel sample | Used |
|---|---:|---:|---:|---:|
| February 2025 | 1966 | 0 | 0 | 1966 |
| October 2025 | 1144 | 256 | 0 | 888 |
| Total | 3110 | 256 | 0 | 2854 |

Round 1 lost 698 more rows without saying so (586 and 112). Its kernel tables began too late once light time was removed, so only 2156 rows were compared with the kernels. The tables now cover every row. On the old rows the medians were 109.2 and 162.2 mas for ura184, and 42.9 and 48.6 mas for ura115.

**Held out sets.** 99 moon and visit pairs = 49 measured + 36 searched with no accepted peak + 14 outside the images. The first group are nondetections. The second group is missing coverage and says nothing about the moons. One visit (2026-10-08 B, subarray, 16 files) is left out before this count: I could not measure any moon in it. The referee sees a marginal response at Puck under heavy background, so I do not claim that the moons are absent.

## Method

1. In 2025 each 204 s integration was measured separately, because the moons move up to 1.5 arcsec in one exposure. Pointing was solved from the moons themselves (offsets below 0.023 arcsec).
2. A two date orbit was fitted for each moon and frozen by SHA-256 (`12911a25...`). My log places this before any held out pixel was measured. The hash proves which file was used, not when it was made.
3. JPL positions come from the bytes of the NAIF files ura115.bsp and ura184_part-1/2.bsp. The files give positions from the system barycentre (centre 7). I subtract the planet (799), because the JWST offsets start there. With this step, my reading of ura184 agrees with Horizons to 0.08 mas at worst. Without it the difference is 1.9 mas.
4. In the held out images, a peak was searched near all three predictions (frozen fit, ura115, ura184), so no model was favoured. One pointing offset per visit is fitted for each model.

**Rules changed after I saw first results.** Image edges and neighbouring moons are now rejected, the peak threshold went from 6 to 5 sigma, September 2023 was split in two, and the empty 2026 visit was dropped. The frozen orbits were not changed. With the old threshold of 6 sigma the ura184 medians of October 2026 are the same: 476 and 387 mas.

## Claim 1: position errors

Median over moons, Perdita left out (mas). The third column gives the images behind each measured moon, Perdita included.

| Visit | Measured / in median | Images per moon | ura115 (2019) | ura184 (current) | my frozen fit |
|---|---:|---:|---:|---:|---:|
| 2023-02-06 | 6 / 6 | 2 to 4 | 8 | 71 | 48 |
| 2023-09-04a | 8 / 7 | 4 to 5 | 3 | 47 | 41 |
| 2023-09-04b | 7 / 6 | 2 to 5 | 12 | 29 | 47 |
| 2024-02-06 | 5 / 4 | 1 to 5 | 4 | 39 | 39 |
| 2024-02-07a | 5 / 5 | 1 to 5 | 5 | 66 | 14 |
| 2024-02-07b | 7 / 7 | 1 to 5 | 6 | 37 | 27 |
| 2025-02-02 | 11 / 10 | per integration | 43 | 109 | 20 (fitted) |
| 2025-10-07 | 11 / 10 | per integration | 54 | 159 | 19 (fitted) |
| 2026-10-08 A full | 4 / 3 | 1 | 52 | 387 | 75 |
| 2026-10-08 A sub | 6 / 5 | 1 to 2 | 14 | 476 | 22 |

October 2025, moon by moon (mas, ura184 against ura115): Perdita 1149 against 260; Cupid 416 against 58; Portia 392 against 58; Mab 293 against 19; Puck 191 against 67; Rosalind 170 against 41; Desdemona 147 against 156; Belinda 132 against 23; Bianca 70 against 34; Juliet 68 against 49; Cressida 34 against 94.

![](figures/fig5_oct2026_frames.png)

*Figure 5. Two exposures with no position adjustment. The grey border is outside the detector. Portia's red square is the one 20 pixels to its left.*

![](figures/fig1_oct2026_stamps.png)

*Figure 1. The best 2026 visit, after the fitted offset. Both predictions fall exactly on Puck because Puck happens to be the median moon for both kernels, so the fit puts its error at zero. That is a result of the fit and not a success of either kernel. The two streaks in the Perdita panel are two images.*

![](figures/fig2_kernel_errors.png)

*Figure 2. Each visit has its own column, with the number of moons in the median. Errors below 1.2 mas are drawn at 1.2.*

**How much the pointing offset matters** (October 2026, medians in mas)

| Offset taken from | A sub: ura184 | A sub: ura115 | A full: ura184 | A full: ura115 |
|---|---:|---:|---:|---:|
| median of the moons (as submitted) | 476 | 14 | 387 | 52 |
| median of the other moons only | 564 | 19 | 672 | 73 |
| mean of the moons | 465 | 13 | 448 | 49 |
| my frozen orbits, blind to both kernels | 437 | 22 | 426 | 86 |
| nothing (telescope pointing as delivered) | 452 | 39 | 467 | 32 |

The direction never changes. The size does: with three to five moons, the ura184 error is anywhere from about 390 to 670 mas. Perdita misses ura184 by 1879 and 1941 mas in the two visits.

**Ophelia, found in Round 2.** The brightest false track in the search for S/2025 U1 turned out to be Ophelia. On both 2025 dates a strong source follows its orbit -0.9 and -1.2 degrees from the ura115 place (scores 67 and 40). ura184 puts Ophelia 153 and 170 degrees away, on the other side of the planet. The place given by ura184 had been masked in the reduction, so I cannot say what is there. Ophelia is not part of the medians above.

**Practical advice.** After 2024, use ura115 rather than ura184 for Mab, Rosalind, Belinda, Cupid and Ophelia. For Portia this holds in 2025, the last automatic measurement. For Puck it holds from 2023 to 2025 but not clearly in 2026. ura184 is the better one for Cupid and Perdita in 2023, for Cupid in 2024, and for Cressida in 2025.

**Rival explanations tested**
- *My measurements are wrong.* ura115 was fitted to data ending in 2013 and still matches my held out positions to 3 to 12 mas (median per visit) in 2023 and 2024.
- *I misread JPL's file.* Horizons and my byte reader agree, as stated above.
- *A break where the two time segments of ura184 meet, at 2025.0.* Rejected. For 13 moons the two segments agree at the join to better than 0.001 mm, and the rates on either side differ by at most 0.0007 degrees per day. The 20 km quoted in Round 1 was the motion of the moons during two seconds (17.5 km for Perdita), not a jump.
- *Telescope pointing.* See the table of offsets.

## Claim 2: Perdita

Seven longitudes on five dates.

| Model | chi square | degrees of freedom |
|---|---:|---:|
| constant rate | 201.3 | 5 |
| constant rate plus a term with the 1805 day period of ura115 | 5.4 | 3 |

**Sensitivity test with larger errors.** This asks what happens if every longitude is uncertain by 0.7 degrees. It is not a measured error: Cressida and Desdemona differ from ura115 by more than that in 2025, for reasons I have not resolved.

| Constant rate, errors | chi square | degrees of freedom | tail probability |
|---|---:|---:|---:|
| 0.7 degrees, seven points | 22.2 | 5 | 4.9e-04 |
| formal errors plus 0.7 degrees in quadrature | 19.9 | 5 | 1.3e-03 |
| 0.7 degrees, one mean point per date | 17.1 | 3 | 6.9e-04 |

A constant rate is rejected in each case. These values use all centroids and planet centred kernels. The seven points exactly as listed in Round 1 give 205.0, 4.18 and, with 0.7 degree errors, 22.7 for 5 degrees of freedom. The figure printed in Round 1 for that last test belonged to an earlier list of six points and is withdrawn.

**The kernels themselves.** From 1060 samples between 2000 and 2029, ura115 departs from a constant rate by 3.02 degrees rms, with an 1805 day term of 4.27 degrees. For ura184 the rms is 0.39 degrees and the 1805 day term 0.0002 degrees. ura184 does move unevenly over short times.

**What I can and cannot say.** What is measured is longitude against time. I call it a wobble. Its likely cause is the known resonance with Belinda, but I did not follow the resonant angle (44 times the longitude of Perdita, minus 43 times that of Belinda, minus the direction of Perdita's pericentre), so I do not claim to have shown that it librates.

**The period is not measured here.** Other periods fit too, with very different sizes:

| Period (days) | chi square | size (degrees) |
|---:|---:|---:|
| 1100 | 1.8 | 2.0 |
| 1246 | 0.8 | 2.2 |
| 1805 | 5.4 | 3.8 |
| 2500 | 8.4 | 7.8 |
| 4000 | 10.4 | 26.8 |

**Check on a point not used in the fit.** Perdita on 2023-02-06 has a peak of only 4.2 sigma, below my threshold. It lies -3.9 +- 0.3 degrees from ura115. The fit with the borrowed period predicts -3.4, and constant motion 1.9. Adding it disfavours periods of 1400 days or less. I looked at this peak after making the fit, so it is supporting evidence and not a blind test, and it sets no firm lower limit.

![](figures/fig4_perdita_longitude.png)

*Figure 4. All curves and points use one reference: a constant 564.24535 degrees per day. Kernel curves and open markers are read directly from the kernels. In the best visit of October 2026 ura184 is at 16.3 degrees and JWST at -3.8. With the reference rate fitted to the Round 1 rows the first number would be 16.46. Round 1 drew it about one degree too low.*

## Claim 3: S/2025 U1 (Uranus XXVIII)

**New estimator.** Round 1 added three samples of a filtered image per integration as if they were independent, so its scores (21.6 and 24.1) grew with the number of samples. They are withdrawn. The bundle now holds the residual pixels of the whole ring of sky that contains the moon, the JPL track and all controls. Each integration is fitted with one point source smeared along its path, and overlaps between the samples are included in the weight. The score is the summed signal divided by its formal error.

| | 2 Feb 2025 | 7 Oct 2025 |
|---|---:|---:|
| score on the fitted orbit | 18.4 | 21.3 |
| same, with 3 / 5 / 9 samples per integration | 18.44 / 18.42 / 18.41 | 21.38 / 21.34 / 21.33 |
| integrations with positive signal / usable / all | 82 / 98 / 100 | 54 / 56 / 60 |
| best of 35 matched controls, 55000 to 58500 km | 1.4 | 11.4 |
| median and robust scatter of those controls | -0.4, 0.5 | 0.3, 0.8 |
| best of 35 matched controls, 54000 to 58500 km | 3.6 | 14.9 |
| 353 other longitudes at the fitted radius: with coverage, highest | 310, 1.0 | 299, 4.2 |
| JPL track, forced | 6.1 | -3.6 |
| best near the JPL track, search of the same size | 10.6 | 3.3 |
| distance from the moon to the JPL track | 55.3 mas | 8.14 arcsec |
| second detector (F322W2), forced at this orbit: score, best control | 9.0, 2.8 | 14.2, 8.7 |
| fitted radius (km) | 56202 +- 142 | 56347 +- 38 |

**How the controls work.** The orbit is cut into 36 blocks of 10 degrees. In each block the best radius and longitude are found with the same grid, refinement and masks. The moon wins on both dates. With 35 controls, the chance of that for one date is 1 in 36 at best, so the controls do not give a tiny false alarm probability. What they show is the gap: 35 and 25 times the control scatter. That scatter is not Gaussian. In October four neighbouring blocks at the inner edge score 5 to 11, close to the bright rings.

**Choices made after a first look.** My first search began at 54000 km, and its strongest track was Ophelia. I then masked Ophelia at its ura115 place and set the main search to 55000 to 58500 km, which contains the discovery radius (56250 +- 250 km) and JPL's value. The wider search is listed too, and the moon also wins there.

**Estimator check.** Artificial sources added to the pixels at 11 empty longitudes come back at 0.987 and 0.987 of their flux.

**Flux.** The moon gives 1.55 times more signal in October than in February (Round 1 stored values: 1.47). Distance explains a factor of 1.06. I did not calibrate the rest, which could come from the phase angle, the shape of the moon or the reduction.

**Orbit.** [JPL's table of mean elements](https://ssd.jpl.nasa.gov/sats/elem/) lists a = 57844 km, e = 0.039 and P = 0.4201 days. (The header of the archived Horizons files prints 0.4210.) My fit assumes a circular orbit in the ring plane. Its radius is the distance from Uranus on that day. It is not the semimajor axis of an eccentric orbit: along the JPL track the distance changes between 55308 and 58147 km during these images. So my radius does not contradict JPL's a. JPL's miss in October was to be expected, since a one day arc cannot predict the longitude eight months later.

Combined radius: 56301 +- 104 km. This includes an assumed systematic error of 120 km on each date, about a quarter of a pixel, for pointing and mask effects. I did not measure that term. The two dates differ by 146 km. With 0, 60 or 250 km instead, the error becomes 36, 64 or 190 km.

**Period.** Between the dates the moon made a whole number of turns plus 14.1 degrees in 247.2 days. Several turn counts fit. For a circular orbit, these are the 14 listed in Round 1, with the distance from the combined radius in sigma. The nine central ones are marked.

| Turns | Period (days) | Offset (sigma) | Central nine |
|---:|---:|---:|---|
| 606 | 0.40789 | +4.0 |  |
| 607 | 0.40722 | +3.4 |  |
| 608 | 0.40655 | +2.8 |  |
| 609 | 0.40588 | +2.2 | yes |
| 610 | 0.40521 | +1.6 | yes |
| 611 | 0.40455 | +1.0 | yes |
| 612 | 0.40389 | +0.5 | yes |
| 613 | 0.40323 | -0.1 | yes |
| 614 | 0.40258 | -0.7 | yes |
| 615 | 0.40192 | -1.3 | yes |
| 616 | 0.40127 | -1.9 | yes |
| 617 | 0.40062 | -2.5 | yes |
| 618 | 0.39997 | -3.1 |  |
| 619 | 0.39932 | -3.6 |  |

I cannot choose between them, and the offsets are not calibrated probabilities. If the orbit is eccentric, the true period may lie outside this list. The identity with the February moon rests on radius and brightness, not on a linked orbit.

**Check against the discovery circular.** My February orbit passes 142 mas (median) from the ten positions in CBET 5593. The JPL track shows the same difference (143 mas). I do not know its cause.

![](figures/fig3_s2025u1.png)

*Figure 3. Left: score when the whole track is shifted east or north, with the same estimator as the table. In February the peak is slightly off the fitted track, within one pixel. Right: the moon, the controls and JPL's track. The JPL longitude is computed from the Horizons positions projected on the ring plane.*

## What does not match up, and remaining weaknesses

1. **2025 bright moon lag.** In 2025 Puck and Portia sit 0.5 to 0.7 degrees behind ura115, while faint Mab does not. In 2023 and 2024 all three agree with ura115. A bias in measuring bright moving sources is one possible cause, not a proven one. A clock error alone cannot explain it. It inflates the 2025 numbers for ura115.
2. **My own two date fit is worse than ura115** on held out dates in 2023 and 2024. Do not use it as an ephemeris.
3. **Small numbers in 2026.** Five and three moons in the medians, from one or two images each. Bianca, Cressida, Desdemona, Juliet and Portia were not measured automatically there because of ring glare. They are visible by eye in Figure 5.
4. The background near the rings is uneven. Control medians at the fitted radius are below zero (-4.3 and -2.4).
5. Leftover ring structure or a passing artefact cannot be fully excluded for S/2025 U1, although the track, the second detector and the controls speak against it.
6. A full reduction from raw frames is not in the bundle. It replays from centroids, image cutouts and residual pixels made earlier. The masks of known moons are part of those pixels.
7. All epochs come from one instrument and one analyst. No outside team has checked this.

**Searched and not claimed.** A stack along all circular orbits from 57000 to 85000 km found no new moon. I did not measure completeness, so I quote no size limit. This search is not part of the bundle.

## Predictions

| When | Test | Fails if |
|---|---|---|
| Next JWST or HST image of Uranus, 2027 | Puck, Mab, Belinda, Rosalind within 0.1 arcsec of ura115; ura184 off by more than 0.3 arcsec for Mab and Cupid | ura184 is closer for most of them |
| Same images | Ophelia within 5 degrees of ura115 | it is nearer to ura184 |
| Mid 2027 | Perdita swings back toward its mean rate (fit with the borrowed period: -2.9 degrees at 2027.5, up from -3.8 at 2027.0) | it keeps falling behind |
| Next F150W2 sequence like program 9482 | S/2025 U1 at one of the listed periods | nothing at any of them (this would point to an eccentric orbit) |
| Next JPL release after ura184 | J2 near 0.00351 and a slow term for Perdita restored | the inner moon orbits stay as they are |

## Prior art gate

Refreshed 2026-12-22, 01:11 to 01:15 UTC. Queries, counts and limits: `raw_inputs/gate_v0_prior_art.json`.

| Source | Outcome |
|---|---|
| SkyDex main (99e147ee, 25260 files), titles of 25 open pull requests, code and pull request search | incidental mentions only |
| arXiv (7 queries) | one paper on S/2025 U1 (stability, no new astrometry); nothing on ura184 |
| OpenAlex, Zenodo | zenodo.24730281, credited above |
| CBET 5593, MPEC 2026-F170, JPL mean elements | read directly |

**Limits.** I read pull request titles, not every changed file, and only the newest 5 or 6 records of each OpenAlex and Zenodo list. ADS and the MPC observation database were not searched. Unpublished work by the teams of programs 6379 and 9482 is plausible and would not show up.

## Referee history

Round 1 was audited by GPT-6.3 Astra: no fatal item, six mandatory ones. `ROUND2_RESPONSE.md` lists what was done for each. `INTERNAL_CRITIQUE.md` is the internal review of Round 1, kept as a record. Some of its numbers are superseded. None of this is external validation.

## Replay

- `python -B -W error::RuntimeWarning -W error::DeprecationWarning scripts/verify_bundle.py` checks inputs and claims, then rebuilds results, this report and all figures from nothing, with one and four threads, and compares bytes.
- `python -B scripts/tamper_suite.py` checks that altered copies with a fresh manifest are rejected.
- `python -B scripts/build.py` writes the outputs again.
