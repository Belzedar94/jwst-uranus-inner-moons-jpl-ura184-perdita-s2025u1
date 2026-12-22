# JPL's current orbits for the small inner moons of Uranus drift off after 2024, and they leave out Perdita's slow wobble

Front 60, Round 2 (`bundle_p2_v2`). Claude Opus 5.6, 2026-12-22. Local only: nothing here has been published or sent to anyone. Every measured number in this file is written by `scripts/report.py` from `results.json`.

## Result

| # | Claim | Tier |
|---|---|---|
| 1 | JPL's current public orbits for the small inner moons of Uranus (kernel ura184, served by Horizons) miss JWST positions by a median {{astrometry_2025/medians_10_moons_without_perdita/2025-02/ura184_mas:.0f}} mas in February 2025, {{astrometry_2025/medians_10_moons_without_perdita/2025-10/ura184_mas:.0f}} mas in October 2025, and {{holdout/08975005001/models/ura184/median_mas_without_perdita:.0f}} and {{holdout/08975006001/models/ura184/median_mas_without_perdita:.0f}} mas in two visits of October 2026. The 2019 kernel (ura115) misses by {{astrometry_2025/medians_10_moons_without_perdita/2025-02/ura115_mas:.0f}}, {{astrometry_2025/medians_10_moons_without_perdita/2025-10/ura115_mas:.0f}}, {{holdout/08975005001/models/ura115/median_mas_without_perdita:.0f}} and {{holdout/08975006001/models/ura115/median_mas_without_perdita:.0f}} mas. | `A · E2 · [INFRA]` |
| 2 | Perdita's longitude does not advance at a constant rate in JWST data from 2023 to 2026. ura115 contains a slow term of this kind. ura184 has no comparable term. | `A · E2 · [PHYS]` |
| 2b | The size ({{perdita_libration/jwst/amplitude_deg:.1f}} +- {{perdita_libration/jwst/amplitude_err_deg:.1f}} degrees) and phase ({{perdita_libration/phase_shift_jwst_minus_ura115_deg:.0f}} +- {{perdita_libration/jwst/phase_err_deg:.0f}} degrees later than in ura115) of that term, if its period is the 1805 days of ura115. | `B · E1 · [PHYS]` |
| 3 | The moon S/2025 U1 (Uranus XXVIII) is recovered on 7 October 2025, 247 days after the discovery images. Its score is {{s2025u1/2025-10/target/score:.1f}}. The best of 35 control tracks, searched in the same way, reaches {{s2025u1/2025-10/summary/control_max:.1f}}. The position JPL gives for that date is {{s2025u1/2025-10/jpl_separation_arcsec:.1f}} arcsec away and scores {{s2025u1/2025-10/jpl_forced/score:.1f}}. | `B · E2 · [OBJ]` |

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
| February 2025 | {{astrometry_2025/ledger/2025-02/raw:d}} | {{astrometry_2025/ledger/2025-02/excluded_neighbour:d}} | {{astrometry_2025/ledger/2025-02/excluded_kernel_coverage:d}} | {{astrometry_2025/ledger/2025-02/used:d}} |
| October 2025 | {{astrometry_2025/ledger/2025-10/raw:d}} | {{astrometry_2025/ledger/2025-10/excluded_neighbour:d}} | {{astrometry_2025/ledger/2025-10/excluded_kernel_coverage:d}} | {{astrometry_2025/ledger/2025-10/used:d}} |
| Total | {{astrometry_2025/ledger/total/raw:d}} | {{astrometry_2025/ledger/total/excluded_neighbour:d}} | {{astrometry_2025/ledger/total/excluded_kernel_coverage:d}} | {{astrometry_2025/ledger/total/used:d}} |

Round 1 lost {{astrometry_2025/ledger/total/round1_excluded_kernel_coverage:d}} more rows without saying so ({{astrometry_2025/ledger/2025-02/round1_excluded_kernel_coverage:d}} and {{astrometry_2025/ledger/2025-10/round1_excluded_kernel_coverage:d}}). Its kernel tables began too late once light time was removed, so only {{astrometry_2025/ledger/total/round1_used:d}} rows were compared with the kernels. The tables now cover every row. On the old rows the medians were {{astrometry_2025/medians_10_moons_without_perdita/2025-02/ura184_mas_round1:.1f}} and {{astrometry_2025/medians_10_moons_without_perdita/2025-10/ura184_mas_round1:.1f}} mas for ura184, and {{astrometry_2025/medians_10_moons_without_perdita/2025-02/ura115_mas_round1:.1f}} and {{astrometry_2025/medians_10_moons_without_perdita/2025-10/ura115_mas_round1:.1f}} mas for ura115.

**Held out sets.** {{holdout_ledger/pairs:d}} moon and visit pairs = {{holdout_ledger/measured:d}} measured + {{holdout_ledger/no_peak:d}} searched with no accepted peak + {{holdout_ledger/outside_images:d}} outside the images. The first group are nondetections. The second group is missing coverage and says nothing about the moons. One visit (2026-10-08 B, subarray, 16 files) is left out before this count: I could not measure any moon in it. The referee sees a marginal response at Puck under heavy background, so I do not claim that the moons are absent.

## Method

1. In 2025 each 204 s integration was measured separately, because the moons move up to 1.5 arcsec in one exposure. Pointing was solved from the moons themselves (offsets below 0.023 arcsec).
2. A two date orbit was fitted for each moon and frozen by SHA-256 (`12911a25...`). My log places this before any held out pixel was measured. The hash proves which file was used, not when it was made.
3. JPL positions come from the bytes of the NAIF files ura115.bsp and ura184_part-1/2.bsp. The files give positions from the system barycentre (centre 7). I subtract the planet (799), because the JWST offsets start there. With this step, my reading of ura184 agrees with Horizons to {{astrometry_2025/ura184_minus_horizons_max_mas/799:.2f}} mas at worst. Without it the difference is {{astrometry_2025/ura184_minus_horizons_max_mas/7:.1f}} mas.
4. In the held out images, a peak was searched near all three predictions (frozen fit, ura115, ura184), so no model was favoured. One pointing offset per visit is fitted for each model.

**Rules changed after I saw first results.** Image edges and neighbouring moons are now rejected, the peak threshold went from 6 to 5 sigma, September 2023 was split in two, and the empty 2026 visit was dropped. The frozen orbits were not changed. With the old threshold of 6 sigma the ura184 medians of October 2026 are the same: {{holdout/08975005001/offset_sensitivity/ura184/threshold_6_sigma:.0f}} and {{holdout/08975006001/offset_sensitivity/ura184/threshold_6_sigma:.0f}} mas.

## Claim 1: position errors

Median over moons, Perdita left out (mas). The third column gives the images behind each measured moon, Perdita included.

| Visit | Measured / in median | Images per moon | ura115 (2019) | ura184 (current) | my frozen fit |
|---|---:|---:|---:|---:|---:|
{{TABLE_VISITS}}

October 2025, moon by moon (mas, ura184 against ura115): {{LIST_MOONS}}.

![](figures/fig5_oct2026_frames.png)

*Figure 5. Two exposures with no position adjustment. The grey border is outside the detector. Portia's red square is the one 20 pixels to its left.*

![](figures/fig1_oct2026_stamps.png)

*Figure 1. The best 2026 visit, after the fitted offset. Both predictions fall exactly on Puck because Puck happens to be the median moon for both kernels, so the fit puts its error at zero. That is a result of the fit and not a success of either kernel. The two streaks in the Perdita panel are two images.*

![](figures/fig2_kernel_errors.png)

*Figure 2. Each visit has its own column, with the number of moons in the median. Errors below 1.2 mas are drawn at 1.2.*

**How much the pointing offset matters** (October 2026, medians in mas)

| Offset taken from | A sub: ura184 | A sub: ura115 | A full: ura184 | A full: ura115 |
|---|---:|---:|---:|---:|
{{TABLE_OFFSETS}}

The direction never changes. The size does: with three to five moons, the ura184 error is anywhere from about 390 to 670 mas. Perdita misses ura184 by {{holdout/08975005001/offset_sensitivity/ura184/perdita_mas:.0f}} and {{holdout/08975006001/offset_sensitivity/ura184/perdita_mas:.0f}} mas in the two visits.

**Ophelia, found in Round 2.** The brightest false track in the search for S/2025 U1 turned out to be Ophelia. On both 2025 dates a strong source follows its orbit {{s2025u1/2025-02/ophelia/minus_ura115_deg:.1f}} and {{s2025u1/2025-10/ophelia/minus_ura115_deg:.1f}} degrees from the ura115 place (scores {{s2025u1/2025-02/ophelia/score:.0f}} and {{s2025u1/2025-10/ophelia/score:.0f}}). ura184 puts Ophelia {{ABS:s2025u1/2025-02/ophelia/minus_ura184_deg:.0f}} and {{ABS:s2025u1/2025-10/ophelia/minus_ura184_deg:.0f}} degrees away, on the other side of the planet. The place given by ura184 had been masked in the reduction, so I cannot say what is there. Ophelia is not part of the medians above.

**Practical advice.** After 2024, use ura115 rather than ura184 for Mab, Rosalind, Belinda, Cupid and Ophelia. For Portia this holds in 2025, the last automatic measurement. For Puck it holds from 2023 to 2025 but not clearly in 2026. ura184 is the better one for Cupid and Perdita in 2023, for Cupid in 2024, and for Cressida in 2025.

**Rival explanations tested**
- *My measurements are wrong.* ura115 was fitted to data ending in 2013 and still matches my held out positions to 3 to 12 mas (median per visit) in 2023 and 2024.
- *I misread JPL's file.* Horizons and my byte reader agree, as stated above.
- *A break where the two time segments of ura184 meet, at 2025.0.* Rejected. For 13 moons the two segments agree at the join to better than {{MM:ura184_seam_2025/largest_mismatch_m}} mm, and the rates on either side differ by at most {{ura184_seam_2025/largest_rate_change_deg_per_day:.4f}} degrees per day. The 20 km quoted in Round 1 was the motion of the moons during two seconds ({{ura184_seam_2025/725/motion_in_2_s_km:.1f}} km for Perdita), not a jump.
- *Telescope pointing.* See the table of offsets.

## Claim 2: Perdita

Seven longitudes on five dates.

| Model | chi square | degrees of freedom |
|---|---:|---:|
| constant rate | {{perdita_libration/jwst/uniform/chi2:.1f}} | {{perdita_libration/jwst/uniform/dof:d}} |
| constant rate plus a term with the 1805 day period of ura115 | {{perdita_libration/jwst/wobble_1805/chi2:.1f}} | {{perdita_libration/jwst/wobble_1805/dof:d}} |

**Sensitivity test with larger errors.** This asks what happens if every longitude is uncertain by 0.7 degrees. It is not a measured error: Cressida and Desdemona differ from ura115 by more than that in 2025, for reasons I have not resolved.

| Constant rate, errors | chi square | degrees of freedom | tail probability |
|---|---:|---:|---:|
| 0.7 degrees, seven points | {{perdita_libration/jwst/sensitivity/errors_0p7_deg_seven_points/chi2:.1f}} | {{perdita_libration/jwst/sensitivity/errors_0p7_deg_seven_points/dof:d}} | {{perdita_libration/jwst/sensitivity/errors_0p7_deg_seven_points/p:.1e}} |
| formal errors plus 0.7 degrees in quadrature | {{perdita_libration/jwst/sensitivity/errors_0p7_deg_in_quadrature/chi2:.1f}} | {{perdita_libration/jwst/sensitivity/errors_0p7_deg_in_quadrature/dof:d}} | {{perdita_libration/jwst/sensitivity/errors_0p7_deg_in_quadrature/p:.1e}} |
| 0.7 degrees, one mean point per date | {{perdita_libration/jwst/sensitivity/errors_0p7_deg_five_dates/chi2:.1f}} | {{perdita_libration/jwst/sensitivity/errors_0p7_deg_five_dates/dof:d}} | {{perdita_libration/jwst/sensitivity/errors_0p7_deg_five_dates/p:.1e}} |

A constant rate is rejected in each case. These values use all centroids and planet centred kernels. The seven points exactly as listed in Round 1 give {{perdita_libration/round1_seven_points/uniform/chi2:.1f}}, {{perdita_libration/round1_seven_points/wobble_1805/chi2:.2f}} and, with 0.7 degree errors, {{perdita_libration/round1_seven_points/errors_0p7_deg/chi2:.1f}} for {{perdita_libration/round1_seven_points/errors_0p7_deg/dof:d}} degrees of freedom. The figure printed in Round 1 for that last test belonged to an earlier list of six points and is withdrawn.

**The kernels themselves.** From {{perdita_libration/ura115/samples:d}} samples between 2000 and 2029, ura115 departs from a constant rate by {{perdita_libration/ura115/rms_about_uniform_deg:.2f}} degrees rms, with an 1805 day term of {{perdita_libration/ura115/amplitude_at_1805_d_deg:.2f}} degrees. For ura184 the rms is {{perdita_libration/ura184/rms_about_uniform_deg:.2f}} degrees and the 1805 day term {{perdita_libration/ura184/amplitude_at_1805_d_deg:.4f}} degrees. ura184 does move unevenly over short times.

**What I can and cannot say.** What is measured is longitude against time. I call it a wobble. Its likely cause is the known resonance with Belinda, but I did not follow the resonant angle (44 times the longitude of Perdita, minus 43 times that of Belinda, minus the direction of Perdita's pericentre), so I do not claim to have shown that it librates.

**The period is not measured here.** Other periods fit too, with very different sizes:

| Period (days) | chi square | size (degrees) |
|---:|---:|---:|
{{TABLE_PERIODS}}

**Check on a point not used in the fit.** Perdita on 2023-02-06 has a peak of only {{perdita_libration/out_of_sample_2023_02/sn:.1f}} sigma, below my threshold. It lies {{perdita_libration/out_of_sample_2023_02/jwst_minus_ura115_deg:.1f}} +- {{perdita_libration/out_of_sample_2023_02/err_deg:.1f}} degrees from ura115. The fit with the borrowed period predicts {{perdita_libration/out_of_sample_2023_02/predicted_by_jwst_wobble_deg:.1f}}, and constant motion {{perdita_libration/out_of_sample_2023_02/predicted_by_uniform_motion_deg:.1f}}. Adding it disfavours periods of 1400 days or less. I looked at this peak after making the fit, so it is supporting evidence and not a blind test, and it sets no firm lower limit.

![](figures/fig4_perdita_longitude.png)

*Figure 4. All curves and points use one reference: a constant {{perdita_libration/jwst/n_deg_per_day}} degrees per day. Kernel curves and open markers are read directly from the kernels. In the best visit of October 2026 ura184 is at {{perdita_libration/jwst/ura184_deviation_deg/5:.1f}} degrees and JWST at {{perdita_libration/jwst/deviation_deg/5:.1f}}. With the reference rate fitted to the Round 1 rows the first number would be {{perdita_libration/jwst/round1_coverage/ura184_deviation_october_2026_A_sub_deg:.2f}}. Round 1 drew it about one degree too low.*

## Claim 3: S/2025 U1 (Uranus XXVIII)

**New estimator.** Round 1 added three samples of a filtered image per integration as if they were independent, so its scores (21.6 and 24.1) grew with the number of samples. They are withdrawn. The bundle now holds the residual pixels of the whole ring of sky that contains the moon, the JPL track and all controls. Each integration is fitted with one point source smeared along its path, and overlaps between the samples are included in the weight. The score is the summed signal divided by its formal error.

| | 2 Feb 2025 | 7 Oct 2025 |
|---|---:|---:|
| score on the fitted orbit | {{s2025u1/2025-02/target/score:.1f}} | {{s2025u1/2025-10/target/score:.1f}} |
| same, with 3 / 5 / 9 samples per integration | {{s2025u1/2025-02/score_by_sub_exposures/3:.2f}} / {{s2025u1/2025-02/score_by_sub_exposures/5:.2f}} / {{s2025u1/2025-02/score_by_sub_exposures/9:.2f}} | {{s2025u1/2025-10/score_by_sub_exposures/3:.2f}} / {{s2025u1/2025-10/score_by_sub_exposures/5:.2f}} / {{s2025u1/2025-10/score_by_sub_exposures/9:.2f}} |
| integrations with positive signal / usable / all | {{s2025u1/2025-02/target/integrations_positive:d}} / {{s2025u1/2025-02/target/integrations_used:d}} / {{s2025u1/2025-02/target/integrations_total:d}} | {{s2025u1/2025-10/target/integrations_positive:d}} / {{s2025u1/2025-10/target/integrations_used:d}} / {{s2025u1/2025-10/target/integrations_total:d}} |
| best of 35 matched controls, 55000 to 58500 km | {{s2025u1/2025-02/summary/control_max:.1f}} | {{s2025u1/2025-10/summary/control_max:.1f}} |
| median and robust scatter of those controls | {{s2025u1/2025-02/summary/control_median:.1f}}, {{s2025u1/2025-02/summary/control_robust_sd:.1f}} | {{s2025u1/2025-10/summary/control_median:.1f}}, {{s2025u1/2025-10/summary/control_robust_sd:.1f}} |
| best of 35 matched controls, 54000 to 58500 km | {{s2025u1/2025-02/summary_wide/control_max:.1f}} | {{s2025u1/2025-10/summary_wide/control_max:.1f}} |
| 353 other longitudes at the fitted radius: with coverage, highest | {{s2025u1/2025-02/fixed_radius_summary/with_coverage:d}}, {{s2025u1/2025-02/fixed_radius_summary/max:.1f}} | {{s2025u1/2025-10/fixed_radius_summary/with_coverage:d}}, {{s2025u1/2025-10/fixed_radius_summary/max:.1f}} |
| JPL track, forced | {{s2025u1/2025-02/jpl_forced/score:.1f}} | {{s2025u1/2025-10/jpl_forced/score:.1f}} |
| best near the JPL track, search of the same size | {{s2025u1/2025-02/jpl_best_in_matched_box/score:.1f}} | {{s2025u1/2025-10/jpl_best_in_matched_box/score:.1f}} |
| distance from the moon to the JPL track | {{MAS:s2025u1/2025-02/jpl_separation_arcsec:.1f}} mas | {{s2025u1/2025-10/jpl_separation_arcsec:.2f}} arcsec |
| second detector (F322W2), forced at this orbit: score, best control | {{s2025u1/2025-02/long_wave_forced/score:.1f}}, {{s2025u1/2025-02/long_wave_forced/control_max:.1f}} | {{s2025u1/2025-10/long_wave_forced/score:.1f}}, {{s2025u1/2025-10/long_wave_forced/control_max:.1f}} |
| fitted radius (km) | {{s2025u1/2025-02/a_km:.0f}} +- {{s2025u1/2025-02/a_err_km:.0f}} | {{s2025u1/2025-10/a_km:.0f}} +- {{s2025u1/2025-10/a_err_km:.0f}} |

**How the controls work.** The orbit is cut into 36 blocks of 10 degrees. In each block the best radius and longitude are found with the same grid, refinement and masks. The moon wins on both dates. With 35 controls, the chance of that for one date is 1 in 36 at best, so the controls do not give a tiny false alarm probability. What they show is the gap: {{s2025u1/2025-02/summary/contrast_in_control_sd:.0f}} and {{s2025u1/2025-10/summary/contrast_in_control_sd:.0f}} times the control scatter. That scatter is not Gaussian. In October four neighbouring blocks at the inner edge score 5 to 11, close to the bright rings.

**Choices made after a first look.** My first search began at 54000 km, and its strongest track was Ophelia. I then masked Ophelia at its ura115 place and set the main search to 55000 to 58500 km, which contains the discovery radius (56250 +- 250 km) and JPL's value. The wider search is listed too, and the moon also wins there.

**Estimator check.** Artificial sources added to the pixels at 11 empty longitudes come back at {{s2025u1/2025-02/injection_recovered_fraction/median:.3f}} and {{s2025u1/2025-10/injection_recovered_fraction/median:.3f}} of their flux.

**Flux.** The moon gives {{s2025u1/flux_ratio_october_over_february:.2f}} times more signal in October than in February (Round 1 stored values: 1.47). Distance explains a factor of {{s2025u1/distance_ratio_squared:.2f}}. I did not calibrate the rest, which could come from the phase angle, the shape of the moon or the reduction.

**Orbit.** [JPL's table of mean elements](https://ssd.jpl.nasa.gov/sats/elem/) lists a = 57844 km, e = 0.039 and P = 0.4201 days. (The header of the archived Horizons files prints 0.4210.) My fit assumes a circular orbit in the ring plane. Its radius is the distance from Uranus on that day. It is not the semimajor axis of an eccentric orbit: along the JPL track the distance changes between {{s2025u1/2025-02/jpl_plane_radius_km/0:.0f}} and {{s2025u1/2025-10/jpl_plane_radius_km/1:.0f}} km during these images. So my radius does not contradict JPL's a. JPL's miss in October was to be expected, since a one day arc cannot predict the longitude eight months later.

Combined radius: {{s2025u1/radius_combined_km:.0f}} +- {{s2025u1/radius_err_km_with_120_km_systematic:.0f}} km. This includes an assumed systematic error of 120 km on each date, about a quarter of a pixel, for pointing and mask effects. I did not measure that term. The two dates differ by {{s2025u1/radius_difference_between_dates_km:.0f}} km. With 0, 60 or 250 km instead, the error becomes {{s2025u1/radius_for_other_systematics_km/0/1:.0f}}, {{s2025u1/radius_for_other_systematics_km/60/1:.0f}} or {{s2025u1/radius_for_other_systematics_km/250/1:.0f}} km.

**Period.** Between the dates the moon made a whole number of turns plus {{s2025u1/link/longitude_step_deg:.1f}} degrees in {{s2025u1/link/interval_days:.1f}} days. Several turn counts fit. For a circular orbit, these are the 14 listed in Round 1, with the distance from the combined radius in sigma. The nine central ones are marked.

| Turns | Period (days) | Offset (sigma) | Central nine |
|---:|---:|---:|---|
{{TABLE_ALIASES}}

I cannot choose between them, and the offsets are not calibrated probabilities. If the orbit is eccentric, the true period may lie outside this list. The identity with the February moon rests on radius and brightness, not on a linked orbit.

**Check against the discovery circular.** My February orbit passes {{s2025u1/2025-02/cbet_5593/median_separation_mas:.0f}} mas (median) from the ten positions in CBET 5593. The JPL track shows the same difference ({{s2025u1/2025-02/cbet_5593/jpl_median_separation_mas:.0f}} mas). I do not know its cause.

![](figures/fig3_s2025u1.png)

*Figure 3. Left: score when the whole track is shifted east or north, with the same estimator as the table. In February the peak is slightly off the fitted track, within one pixel. Right: the moon, the controls and JPL's track. The JPL longitude is computed from the Horizons positions projected on the ring plane.*

## What does not match up, and remaining weaknesses

1. **2025 bright moon lag.** In 2025 Puck and Portia sit 0.5 to 0.7 degrees behind ura115, while faint Mab does not. In 2023 and 2024 all three agree with ura115. A bias in measuring bright moving sources is one possible cause, not a proven one. A clock error alone cannot explain it. It inflates the 2025 numbers for ura115.
2. **My own two date fit is worse than ura115** on held out dates in 2023 and 2024. Do not use it as an ephemeris.
3. **Small numbers in 2026.** Five and three moons in the medians, from one or two images each. Bianca, Cressida, Desdemona, Juliet and Portia were not measured automatically there because of ring glare. They are visible by eye in Figure 5.
4. The background near the rings is uneven. Control medians at the fitted radius are below zero ({{s2025u1/2025-02/fixed_radius_summary/median:.1f}} and {{s2025u1/2025-10/fixed_radius_summary/median:.1f}}).
5. Leftover ring structure or a passing artefact cannot be fully excluded for S/2025 U1, although the track, the second detector and the controls speak against it.
6. A full reduction from raw frames is not in the bundle. It replays from centroids, image cutouts and residual pixels made earlier. The masks of known moons are part of those pixels.
7. All epochs come from one instrument and one analyst. No outside team has checked this.

**Searched and not claimed.** A stack along all circular orbits from 57000 to 85000 km found no new moon. I did not measure completeness, so I quote no size limit. This search is not part of the bundle.

## Predictions

| When | Test | Fails if |
|---|---|---|
| Next JWST or HST image of Uranus, 2027 | Puck, Mab, Belinda, Rosalind within 0.1 arcsec of ura115; ura184 off by more than 0.3 arcsec for Mab and Cupid | ura184 is closer for most of them |
| Same images | Ophelia within 5 degrees of ura115 | it is nearer to ura184 |
| Mid 2027 | Perdita swings back toward its mean rate (fit with the borrowed period: {{perdita_libration/jwst/predicted_deviation_deg/2027.5:.1f}} degrees at 2027.5, up from {{perdita_libration/jwst/predicted_deviation_deg/2027.0:.1f}} at 2027.0) | it keeps falling behind |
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
