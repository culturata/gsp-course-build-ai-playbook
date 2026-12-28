# Lessons from the field

**Work in progress.** Find a symptom, run the linked check, then record the result on the [private review sheet](../templates/pre-beta.md). Each ID stays with the lesson across revisions. The phase numbers match the [build playbook](../COURSE_BUILD_PLAYBOOK.md).

| ID | Phase | Symptom and investigation | What to verify on the next build |
| --- | --- | --- | --- |
| L01 | 2 | [The drawing fits at one end and drifts at the other](field-notes.md#the-aerial-looks-convincing-but-the-shots-feel-wrong) | Check rotation and scale at an independent landmark before tracing. |
| L02 | 6 | [The tee is clear but a normal shot hits branches](field-notes.md#a-clear-tee-still-feels-impossible) | Check ordinary carries from every start. Compare a clear line with a deliberately blocked line on a test copy. |
| L03 | 3, 5 | [A seam appears after a fairway redraw](field-notes.md#the-fairway-has-a-dark-hairline-or-a-kink) | Compare shared vertices, edge colors, grass masks and actual lies on both sides. |
| L04 | 3, 4 | [A path forks oddly or a bunker has a spike](field-notes.md#a-cart-path-or-bunker-looks-wrong-from-above) | Check widths across bends, driveway joins and bunker faces from ground level. |
| L05 | 4, 5 | [The deck passes the scan but hides a bank gap](field-notes.md#a-bridge-passes-every-vertical-drop-but-has-a-black-hole-beneath-it) | Inspect underneath from both banks and test side rolls separately from center rolls. |
| L06 | 7 | [A creek flashes blue or a pond has a cutout edge](field-notes.md#the-pond-looks-like-a-cutout-or-the-creek-flashes-blue) | Look across the bank at low angles and revisit the former shoreline after a change. |
| L07 | 10 | [A clean boundary gives the wrong ruling](field-notes.md#a-line-looks-tidy-but-gives-the-wrong-ruling) | Confirm the local rule and play real entries from each relevant direction. |
| L08 | 8, 10 | [Distant trees change color or performance drops](field-notes.md#the-trees-go-black-or-the-frame-rate-falls) | Watch the same tree through distance transitions and compare repeat flights under matched load. |
| L09 | 10 | [The total is right but the back nine is zero](field-notes.md#a-clean-card-or-preview-belongs-to-yesterdays-build) | Run the [arithmetic check](../tools/check_card.py) and inspect the reopened card and layout images separately. |
| L10 | 10 | [Every check passes and the course still looks wrong](field-notes.md#every-check-passes-and-the-course-still-looks-wrong) | Label each result written, built, checked, seen or played. Plant a known fault before trusting a check. Reconcile every tee and pin with the designer’s [manual review](../templates/pre-beta.md). |
| L11 | 7 | [New water has the wrong color or a hard color jump](field-notes.md#new-water-reflects-the-wrong-place) | Find which reflection probe each water surface uses, then judge the color in game. |
| L12 | 7, 10 | [A thin strip of ground runs along a creek](field-notes.md#a-thin-strip-splits-the-water) | Look for narrow gaps between water pieces and compare them with the penalty and boundary lines. |
| L13 | 4 | [The tee is level but sits in a bowl](field-notes.md#a-level-tee-sits-in-a-bowl) | Compare the height of each tee with the ground around it as well as its slope. |
| L14 | 2 | [Accurate terrain shows ground that no longer exists](field-notes.md#the-survey-is-older-than-the-course) | Compare the survey date with opening and renovation dates before tracing. |
| L15 | 10 | [The simulator crashes when the course is selected](field-notes.md#the-course-crashes-when-it-is-selected) | Check the layout file for null values and unfinished holes, then load the exact candidate. |
| L16 | 10 | [An updated listing still delivers the old build](field-notes.md#the-update-still-delivers-the-old-build) | Read back the version, layout file, download link and package digest after saving. |

## Worked example · L09

A synthetic tee has nine 100-unit holes and nine 120-unit holes. The export shows OUT 900, IN 0 and TOTAL 1980. A check of the overall total alone passes. The [regression test](../tests/test_card.py) requires the checker to flag IN. A control with IN 1079.6 allows for rounded hole values. The test cannot identify an omitted tee or a stale image.

## How a lesson earns a place

1. **Observe privately.** Keep the original build, exact reviewer wording, screenshots and measurements in your private project. Give the observation a local ID. Record what the earlier check actually measured.
2. **Reproduce.** Find a failing case and a nearby control that should pass. Separate an editor measurement, a simulated result and an in-game observation. Record versions when behavior depends on a tool.
3. **Generalize.** Search this index for the same failure mechanism. Extend an existing row or add the next unused ID. Use invented data and describe the smallest check another builder can repeat. Mark uncertain causes as open questions.
4. **Review.** Update the relevant phase, field note and checklist together. Add a synthetic test when the claim is measurable. Use the [contribution guide](../CONTRIBUTING.md) for public review.
5. **Revisit.** At the next applicable build, run the check on the new export. Record exceptions and corrections. If a lesson becomes obsolete, keep the ID and explain what superseded it.

These entries describe checks to perform. Only the scorecard arithmetic example has an automated course-data test here. A human still needs to evaluate the actual course.
