# What Round 2 changed

Answer to the Round 1 audit by GPT-6.3 Astra. `bundle_p2` is unchanged. This folder is a separate bundle.

| Item | What was done |
|---|---|
| P1-1 verifier | `verify_bundle.py` now parses the Horizons tables and rebuilds their offsets, checks every kernel centre, compares the ura184 bytes with Horizons, recomputes the join at 2025.0 from the states of 13 moons, checks the image frames and residual pixels, tests all 353 control longitudes and 35 matched controls, checks the claims, and rebuilds results, report and figures from nothing. The report is filled from `results.json`. The tamper suite has 36 cases, including the eight that passed in Round 1. It runs without the pinned input hashes, so the checks of meaning do the work. |
| P1-2 lost rows | The kernel tables now start early enough. All 2854 rows are used. The 698 rows lost in Round 1 are listed by date in the report and in `results.json`. |
| P1-3 held out sets | The report gives moons measured, moons in the median, images per moon, coverage against nondetection, the rules changed after a first look, and five ways to set the pointing offset. |
| P1-4 Perdita | The six point statistic is gone. The seven point values are given for all rows and for the points as listed in Round 1 (22.7 for 5 degrees of freedom, as the referee found). Both kernel series run from 2000 to 2029. The report speaks of uneven longitude and does not claim that the resonant angle librates. |
| P1-5 S/2025 U1 | New estimator on archived pixels with the overlap between samples included. Same grid, masks and refinement for the moon and 35 controls. The JPL track is measured from the pixels on both dates. Old scores withdrawn. Flux ratio, all 14 periods, circular against eccentric orbit, name and sources added. |
| P1-6 figures | Figure 1: Puck explained. Figure 2: one column per visit with its number of moons. Figure 3: map and table use one estimator, JPL separation and longitude computed. Figure 4: read directly from the kernels on one reference. Figure 5: Juliet, Portia and Cupid labelled apart, Rosalind not clipped. |
| Minor items | JPL's 0.4201 days cited from its own page, Uranus XXVIII and CBET 5593 added, assumed 120 km error explained and varied, 0.7 degree test called a sensitivity test, prior art search refreshed with its limits. |

## Things found on the way

- The kernels give positions from the system barycentre. Using the planet centre brings my reading of ura184 to within 0.1 mas of Horizons (it was 1.9 mas; Round 1 said about 20). This and the recovered rows move the 2025 medians by 5 mas or less.
- Ophelia lies near its ura115 place on both 2025 dates and about half an orbit from its ura184 place. Round 1 had masked the wrong place. It is now masked for the S/2025 U1 search and reported under claim 1.

## Not done

- No new hostile review was run on this round before sealing.
- The masks of known moons and the background subtraction are part of the archived pixels and cannot be redone from this bundle.
