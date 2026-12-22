# Internal critique of bundle_p2

**Record of the Round 1 review. It describes `bundle_p2`. Several numbers below are superseded by `REPORT.md`.**

Hostile referee pass, 2026-12-22. Offline, bundle treated as read only. Scratch code: `scout/ref/r.py`, `p.py`, `o.py`, `q.py`.

**Verdict.** No FATAL item. The large ura184 misses for Cupid, Mab, Rosalind and Perdita in 2025 and 2026 survive an independent recomputation. The Perdita section, the S/2025 U1 wording, some advice and the tiers need changes.

## Independent recomputation (passed)

Own code: Uranus vector plus moon vector, exact tangent projection, light time to Uranus and then to the moon, TDB = UTC + 69.184 s. Kernel centre is 7 (Uranus system barycentre) in every record I inspected.

| Case | ura184 (mas) | ura115 (mas) | Report agrees |
|---|---:|---:|---|
| Mab 2025-10 | 292.6 | 20.2 | yes |
| Cupid 2025-10 | 413.5 | 48.4 | yes |
| Mab 2026-10-08 A sub | 476 | 20 | yes |
| Cupid 2026-10-08 A sub | 830 | 18 | yes |

My kernel difference vectors match the bundle to better than 0.6 mas for all measured moons in all nine held out visits. A clock, light time or centre error cannot fake the misses: in October 2025 ura184 is wrong by +659 s for Cupid and -580 s for Portia, opposite signs. The best single clock shift lowers the ura184 median only from 109 to 93 mas (February 2025) and from 243 to 213 mas (October 2025, my version without the neighbour cut).

## Items

1. **MAJOR. One of the six Perdita points is off its orbit, and this is not disclosed.** The 2023-09-04 peak (7.8 sigma) lies 142 mas away from the ura115 track at any time shift, and 164 mas from the ura184 track. The assumed error is 25 mas. The other Perdita points are 2 to 20 mas off the ura115 track. `results.json` already shows it (`cross_mas` 146.1). It is either a wrong peak or a blended one.
   Effect: dropping it, constant rate is still rejected (chi square 80 for 5 points on 4 dates), but the 1805 day amplitude moves from 3.7 to 5.0 degrees.
   *Fix:* drop or flag the point, state both amplitudes, and do not quote 3.7 as a measurement.

2. **MAJOR. "Any wobble period from about 1100 to 4000 days fits nearly as well" conflicts with the out of sample check.** The prediction for 2023-02-06 depends strongly on the period. Relative to ura115 it is about 0.0 degrees for 1200 days, -1.7 for 1400, -3.4 for 1805 and -4.6 for 2500. Observed: -3.9 +- 0.3. The check therefore passes only because 1805 days was borrowed from ura115, while the periods that fit the six points best (1200 to 1300 days, chi square 0.7 to 0.9) fail it badly.
   With all seven points: chi square 53 at 1200 days, 13.2 at 1400, 4.5 at 1800, 7.2 at 2500, 10.4 at 4000, and 499 for constant rate.
   *Fix:* say the check tests "constant rate" against "wobble with the ura115 period", show the prediction for several periods, and replace weakness 3 with the seven point scan, marked as conditional on a 4.2 sigma peak.

3. **MAJOR. A false or contradictory peak is counted as "measured" and not mentioned.** Rosalind in 2026-10-08 B sub (9.3 sigma) is about 509 mas from ura115 and 129 mas from ura184 (approximate pointing offset taken from the A visits). Two and a half hours earlier Rosalind is 14 mas from ura115 and 449 from ura184. Both cannot be right. No other listed moon is within 2.9 arcsec of the peak. So the 5 sigma rule admits bad peaks, and this one happens to favour ura184. The visit leaves the table only because it has one reference moon.
   *Fix:* report it, inspect the stamp, and state how many of the 43 are doubtful (at least Rosalind B sub and Perdita 2023-09-04).

4. **MAJOR. The practical advice does not match the data.** Puck in 2026 is 0 against 0 mas in A sub, and in A full ura184 is closer (58 against 94 mas), so "ura115 is better for Puck in 2023 to 2026" is not shown. The Puck ranking there depends on the offset: with no offset it is 32 against 112 and 91 against 139 in favour of ura115. Cupid is omitted: in all three 2023 and 2024 measurements ura184 is better (26 against 91, 13 against 103, 19 against 77 mas), then it fails from 2025. Cressida is better in ura184 in February 2024 too (37 against 77).
   *Fix:* give a moon by date table, limit the Puck advice to 2023 to 2025, and add Cupid.

5. **MAJOR. "JPL's orbit puts it on the opposite side" sounds like a finding, but any phase was equally likely.** The report's own February radius error (148 km) alone gives about 0.4 percent in period, or 2.3 revolutions over 247 days. The JPL and JWST periods (0.4201 and about 0.403 days) differ by about 25 revolutions. The 8.1 arcsec miss carries no information beyond "the discovery arc could not predict October".
   *Fix:* say that, and move the offset out of the headline claim.

6. **MAJOR. The alias list holds only for a circular orbit.** The spacing (0.00066 days) and the nine listed values are arithmetically right. But JPL lists e = 0.039, for which radius over a short arc can differ from the semimajor axis by up to 3.9 percent (about 2200 km), far beyond the 107 km used to weight the list. The true period could then lie outside 0.4006 to 0.4059 days, and the prediction "nothing at any of them" would not be a fair test.
   *Fix:* label the list "if circular", fit with free e or give the wider range, and drop the implied probabilities.

7. **MAJOR. Tier inflation, see the table below.**

8. **MINOR. The headline picks the better 2026 visit.** It quotes 476 against 14 mas. The other visit gives 387 against 52. Both support the claim. *Fix:* quote both.

9. **MINOR. Text against `results.json`.**
   - Weakness 1 says "up to 80 s of motion". Puck in October 2025 is 104.5 s.
   - Weakness 1 says Puck, Portia and Mab "all agree with ura115 at other dates". Puck in 2026 A full is off by +0.47 degrees (94 mas).
   - Weakness 1 names only Puck and Portia. Juliet (-0.37, -0.55 degrees), Belinda (-0.31, -0.12) and Rosalind (-0.27, -0.32) also lag in 2025. A 40 s common shift lowers the ura115 median from 43 to 30 mas in February, so a timing bias should be considered next to the brightness explanation.
   - The JPL period 0.4201 days follows from a = 57844 km, but the Horizons header in `raw_inputs` prints 0.4210. *Fix:* cite the source of 0.4201.
   - The other numbers I compared (both position tables, closure counts, Perdita and S/2025 U1 values) agree after rounding.

10. **MINOR. Matching rule and offsets.** Searching near all three predictions is fair in design. The separate offset helps ura184, as stated: in 2023-09-04 its median is 39 mas with its own offset and 104 with the ura115 offset. Leaving Perdita out hides nothing: including it, 2026 A sub is 482 against 16 mas. With 4 to 6 moons, a componentwise median can force one moon to exactly 0 (Puck, 2026 A sub), so single residuals are not independent. The 2025 rows have no such offset, so the table mixes two metrics. *Fix:* add a note.

11. **MINOR. Perdita statistics.** Six points on five dates against constant, rate, sine and cosine leave 2 degrees of freedom, and the period was fixed from ura115. Errors are assumed (20 to 25 mas), not measured. With 0.7 degree errors, the size of the 2025 bright moon lag, constant rate still gives chi square 18.8 for 4 degrees of freedom, so the need for a departure is robust. A quadratic drift gives 31 with nominal errors. I scanned the mean rate by +-6 degrees per day: no whole revolution alias brings constant rate below 166. *Fix:* state the degrees of freedom and this alias result.

12. **MINOR. The 4.2 sigma peak is credible but was selected after the fact.** Outside four ring residuals (35 to 43 sigma), the next highest of about 175 peaks in that stamp is 3.4 sigma, and it lies 2 mas off the ura115 track. The threshold was lowered after seeing the fit. It is "not used in the fit", not a blind test. *Fix:* say so.

13. **MINOR. Useful evidence left out.** A 10.4 sigma peak sits at (+0.33, +0.18) in the 2024-02-07b Perdita stamp, marked "not covered". It gives -0.78 degrees from ura115, against -0.82 the day before. Perdita in 2026 B full (29 sigma) gives about -1.6, against -1.9 and -1.5 in the A visits (approximate offset). Both support claim 2. *Fix:* add them as flagged checks.

14. **MINOR. S/2025 U1 significance and identity.** The control longitudes are not centred on zero: medians are -5.4 and -2.9, with scatter 2.3 and 2.4. Quote the contrast with the controls (about 11 to 12 times their scatter) next to 21.6 and 24.1. The detection is sound: all six October exposures are positive (4.1 to 14.1) and the long wave detector finds the same longitude within 0.07 degrees. Identity rests on radius (56208 +- 148 against 56343 +- 48 km), not on a linked orbit. The stored flux is 1.47 times higher in October, and distance explains only about 6 to 12 percent of that. Ophelia and Cordelia are not in the neighbour list. *Fix:* disclose the flux ratio and say in one line why Ophelia is excluded.

15. **MINOR. Wording and figures.** Title: "Perdita's libration is missing" should read "missing from ura184". Figure 4 draws ura184 as a flat line at zero, but its mean rate (564.2580) differs from the fit (564.2452) by about 4.7 degrees per year, so the line hides a 12 degree miss in October 2025. "Signal to noise noise floor" repeats a word. Figure 1 shows Portia and Juliet, which are not in the measured set. The caption should say so.

## Recommended tiers

| Claim | Report | Referee | Reason |
|---|---|---|---|
| 1. ura184 misses | S E2 INFRA | **A E2 INFRA** | zenodo.24730281 already showed ura184 is wrong, why (J2), and that older kernels fit 2023 JWST images. The new part is the 2025 and 2026 size. The scale says to use the lower class when two are defensible. S could be argued if JPL acts on it. |
| 2. Perdita | A E2 PHYS | **A E2 PHYS** only for "JWST rejects a constant rate, and ura184 has one". **E1** for amplitude, phase and period | Items 1, 2 and 11. The resonance itself is prior art. |
| 3. S/2025 U1 | A E2 OBJ | **B E2 OBJ** | The recovery is solid, but the scale gives A to a link that allows prediction at another opposition. The period is ambiguous, so it does not. A once one alias is chosen. |

## Checks not done

- No raw JWST frames, distortion, pointing or time stamps were re-reduced. I started from the stored centroids, stamps and windows.
- I did not reread the NAIF files or compare Horizons with the kernels. I used the extracted positions.
- I did not read the Zenodo note or the arXiv papers. Prior art is judged from the report and the gate file.
- I did not run `verify_bundle.py` or `tamper_suite.py`. I did check the manifest hashes and the frozen file hash, and all match.
- I did not refit S/2025 U1 with eccentricity, or the two date orbits.
- I did not test the new moon search, the segment join claim, or whether the orbit file was frozen before the held out pixels were measured.


## Responses by the author

| Item | Action |
|---|---|
| 1 Perdita 2023-09-04 off its track | Fixed. In each single frame the moon is on the track. The offset came from stacking two exposure groups taken at different times. They are now separate points (cross track 15 and 3 mas). |
| 2 Period claim against out of sample check | Fixed. The report now says periods below about 1500 days are disfavoured once the 2023-02 peak is added, and that the check depends on the borrowed period. |
| 3 Rosalind in 2026 B sub | Fixed. The frames show no moon at all, not even Puck. The visit is excluded and this is stated. |
| 4 Practical advice | Rewritten moon by moon, with Puck and Cupid exceptions. |
| 5 Opposite side wording | Rewritten. The miss was to be expected from a one day arc. |
| 6 Circular alias list | Stated as valid for a circular orbit only. |
| 7 Tiers | Accepted: claim 1 now A, claim 3 now B, wobble size and phase now E1. |
| 8, 9, 10, 12, 14, 15 | Text and figures corrected (both 2026 visits quoted, 105 s, single zero residual, selection of the 4.2 sigma peak, control medians, title, Figure 4 now shows the real drift of ura184). |
| 11 | The referee test with 0.7 degree errors is quoted. |
| 13 | Not added to the fit. The extra peaks remain listed only in the critique. |
