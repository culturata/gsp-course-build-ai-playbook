# Designer review before beta

Copy this sheet outside the public repository. Use one sheet per layout and tested export. Enter evidence paths privately in the [issue log](review.csv). A checkmark means someone completed the specified check. Use “unverified” for missing evidence and explain any inapplicable items.

| Record | Value |
| --- | --- |
| Candidate digest, build and layout | |
| Designer, reviewer and date | |
| Course tool and simulator versions | |
| Enabled holes, starts and pin days | |
| Intended maximum green speed and conditions | |
| Open findings and incomplete scans | |

## Designer record

Complete this privately for each layout. The designer reviews every item personally, including work assisted by software or AI. Record one row per hole and expand it for alternate starts and pin days. List the IDs checked so duplicate views cannot hide an omission.

| Hole | Tee camera IDs viewed / expected | Pin days reviewed / expected | Max Stimp used | OB and hazard loops flown | Inspector findings and retest |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

## Review each hole

- [ ] Walk the tee, landing area, green, ground edges and the underside of each crossing. Inspect both sides of every bridge.
- [ ] Look along every creek and shoreline in the simulator. Check for color jumps, thin strips of ground and water outside its penalty area.
- [ ] Compare the height of each tee with the ground around it.
- [ ] In GreenKeeper fly the entire out-of-bounds line and every hazard loop. Check ruling evidence, stakes, drop points and neighboring holes.
- [ ] Turn on Collider Inspector and repeat the flight. Tour the rest of the course as well. Inspect buried surfaces, crossings and side contact. Use the color guide below.
- [ ] Click every camera icon for every enabled tee set. Review alternate starts at player height. Count inspected starts against the actual layout.
- [ ] Test likely shot windows and compare disputed trees with source imagery and terrain heights.
- [ ] Set Check Stimp on Pins to the intended maximum for this layout. Review each day against the applicable Pin Placement Guide. Inspect the cup and the surrounding 3 ft and 10 ft neighborhoods. Check rolls at ordinary and maximum speeds. Restore temporary settings.
- [ ] Inspect the scorecard, routing, imagery, par, distances, text, tees and conditions. Repeat for every alternate nine.

### Collider Inspector color guide

Most playable surfaces should show pink mesh colliders. Expect green on tree trunks and limbs and blue spheres for leaves. Some objects can be yellow. Check their intended role. Treat red as a missing collider physics warning and investigate every green non-tree. Identify the object, verify the mesh and physics material, then test contact. Keep intentionally unreachable scenery visual-only where supported by evidence. Never dismiss an unexplained warning.

## Test the export

- [ ] Run the full Beta Submission Assistant and its separate ground scan. Record warnings, skipped or incomplete profiles and clean controls. Reproduce, fix and rerun against the rebuilt export.
- [ ] Watch complete benchmark flights with vegetation visible. Mark hole and timestamp for every anomaly. Repeat under comparable load and report per-hole performance.
- [ ] Play several rounds in the simulator. Record actual shots for disputed lies, side rolls, long misses and relief. Distinguish practice placement from normal-play rulings.
- [ ] Compare reopened files with the tested version. Check new images, scorecard and benchmark provenance. Verify the package matches the reviewed candidate.

## Close the review

- [ ] Record the full benchmark viewing date, including transitions, and the dates and findings from several GSPro rounds. A score, selected frames or a practice placement cannot certify those checks.
- [ ] Reconcile the tee and pin totals, document the outcome of every Assistant flag and repeat affected checks on the final digest. Hold beta for missing evidence or unresolved faults.
- [ ] Record designer name, date and reviewed digest privately. Check current community requirements. Volunteer human review remains necessary for publishing approval.

- [ ] Every finding has a disposition, a reason it was missed, before and after evidence and a repeatable check. Explain any remaining uncertainty.
- [ ] The designer completed the manual review and approved this exact candidate for critique. Keep one course in review at a time so lessons carry forward.
- [ ] A human handles submission and communication under the current community rules. Keep independent publication approval separate from beta feedback.
- [ ] After an update is saved, reopen the form. Read back the version, layout file, download link and package digest.
- [ ] Match new findings to the [lesson index](../docs/lessons.md). Carry the relevant checks into the next handoff. Keep source evidence private.
