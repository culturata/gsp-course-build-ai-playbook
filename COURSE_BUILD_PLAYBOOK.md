# Building a simulator course

[Lesson index](docs/lessons.md) · [Video field guide](docs/videos.md) · [Troubleshooting](docs/field-notes.md) · [Manual review sheet](templates/pre-beta.md)

> **Work in progress (WIP)** — Test each phase on a private copy and record what you verified. The checklist does not establish release readiness.

This playbook follows a course from a blank workspace to a recoverable release. The examples use the OPCD workflow for GSPro. Choose equivalent operations if your editor differs. Verify file formats and compatible editor versions with the tool provider. Use only assets and survey data cleared for your intended distribution.

**Start with one hole.** Choose a representative tee, a turning point, a landing area and a green. Include a crossing or a shoreline if possible. Complete a playable slice and measure it before repeating the method across the property.

At each checkpoint record the input and output digests, operator, evidence, failures and recovery steps. An unsupported measurement stays open. The [inspection guide](docs/build.md) explains how to detect common false passes. Store actual project records outside this repository.

## 0. Scope and recovery

Identify the site, routing date, nines, alternate layouts and practice areas. Decide who approves appearance, rules and release. Assign one screen operator and one writer per output. A person can fill multiple roles. An assistant can take a task with the same instructions and evidence requirements.

Inventory available storage for a master, disposable build, temporary imports and rollback. Save a verified baseline before opening an existing project. Restore a sample to an isolated directory and compare hashes. Start a [handoff](templates/handoff.md) with anything that must remain untouched.

**Checkpoint** A new operator can identify the correct copy and roll it back without consulting chat history.

## 1. Project and toolchain

Record the supported engine, editor, exporter and plugin versions. Use a clean, compatible template. Keep source drawings, scene files, terrain, generated outputs and evidence separate. Use relative project paths in scripts. Bind machine-specific paths in private configuration.

Export a small reference scene and reopen it in the intended viewer. Check dimensions, axis orientation, materials, lighting, player height and collision. Keep this baseline to diagnose later tool upgrades.

**Checkpoint** A known distance and a known surface survive export and reload.

## 2. Terrain and course identity

Record terrain units, vertical datum, origin, image dates and usage rights. Align the orthophoto to independent landmarks distributed around the site. Reserve at least one landmark as a check. Compare shading and height profiles where a green, bunker or embankment should change grade. Separate tree heights from bare ground. Compare the survey date with opening and renovation dates, because accurate data can describe ground that has since been rebuilt.

Build a view list for each hole. Find a tee view, a landing view, the green looking back and a low view of each crossing. Look for local details that repeat at playing height. Start with a venue-linked account or official tour, then use public tags to find other angles. Optional search services need budget and access checks. Compare imagery dates with renovations. Record uncertainty and leave disputed features unchanged.

**Checkpoint** Show the layout overlay and measured residuals at the withheld landmarks. A match at the clubhouse alone is insufficient.

## 3. Trace playable surfaces

Use separate vector layers for turf, sand, paths, structures, water and reference marks. Preserve editable centerlines. Build path edges from measured widths and inspect perpendicular sections at bends. Unite continuous paths, connect driveways where confirmed and retain intentional breaks. Compare bunker outlines against both aerials and shadows.

Check for duplicate nodes, crossings, open loops, tiny slivers and narrow pinches. Simplify a copy and measure deviation near corners and junctions. Review the whole property and detailed crops before sending any file to an external processor.

**Checkpoint** Every intended join is connected and every deliberate separation is documented.

## 4. Build the ground mesh

Check scale on import into the mesh editor. Preserve a pre-edit copy. Use enough subdivisions to describe bunker lips, banks and smooth transitions. Inspect edge continuity, triangle orientation and face materials. Compare visible and collision geometry. Sample ground from above and sweep along seams from both sides. Look beneath coverings for hidden gaps.

Level usable tee areas with gradual transitions into adjacent slopes. Compare each tee height with the ground around it so a level pad does not end up in a bowl. Align mowing to the intended hole direction. Retain green contours supported by measured terrain.

**Checkpoint** A cross-section through each high-risk join and an oblique view agree. Retest after triangulation.

## 5. Assemble and export

Import into the target engine without overwriting the baseline. Map every visible ground material to the intended playable lie. If the design calls for regular rough everywhere, verify the exported collision surface even where a darker texture suggests a different cut. Check turf blending under multiple lighting angles.

Roll a ball along bridge centers, edges and side approaches. Inspect entrances, deck sides, abutments and the underside. Confirm the space beneath remains correct for the actual crossing. Retest nearby terrain after any repair.

**Checkpoint** Reopen a fresh export. Verify lies and bridge contact independently of appearance.

## 6. Trees and tee windows

Estimate canopy height from surface and terrain measurements in matching units. Compare representative crowns with ground photography. Mark unknown species or obscured trunks. Test every enabled tee with conservative, typical and longer carries, alternate launch heights and normal curvature in both directions. Record launch assumptions and where each path approaches foliage. Model uncertainty separately from measured contact.

Inspect camera views and playable collision independently. Show an authentic obstruction to the owner before moving it. Remove unnecessary collision only on scenery demonstrated to be unreachable across neighboring holes and practice routes.

**Checkpoint** Each flagged obstruction has a hole, tee, location, reference comparison and decision.

## 7. Water and banks

Trace each shoreline, compare water heights and inspect neighboring surfaces for overlap. Confirm whether a depression is actually wet. Inspect grass at the waterline from a low angle. Keep blades off hard surfaces and avoid continuous artificial reed borders. Validate the playable bank and the rule boundary separately. Give new water its own reflection source, look for narrow gaps between water pieces and judge the final color in the simulator.

**Checkpoint** Walk both banks and inspect reflected edges, bridge openings and likely entry and relief positions.

## 8. Vegetation and distant scenery

Use local plant patterns and varied spacing. Mask pavement, sand, decks and intended clearings. Check the visible width of foliage, including blades extending beyond planting points. Match distant tree color and silhouette to nearby vegetation. Watch moving views for abrupt changes of detail or shadows.

**Checkpoint** Compare a fixed route before and after each optimization. Record the hardware, display, load and visible differences.

## 9. Recognizable details

Prioritize permanent features that help a player recognize a shot. Compare an approach from the same position and field of view as a reliable reference. Match silhouettes, proportions and weathering before adding small props. Use original or cleared materials. Test visibility from neighboring holes. Keep the course readable from ordinary tee height.

**Checkpoint** The owner reviews matched images, performance impact and any proposed visible changes.

## 10. Play and review

Verify every layout, tee, pin day, hazard, boundary, condition and scorecard. Use the [inspection matrix](docs/build.md) and [review log](templates/review.csv). Check pin slopes and roll at maximum intended green speed. Inspect meshes with collision visualization enabled. Watch the whole benchmark. Reproduce real drops and penalties during normal play. Record placement tests separately. Label each result as [written, built, checked, seen or played](docs/field-notes.md#every-check-passes-and-the-course-still-looks-wrong) so that a passing scan is never reported as a played hole.

Before beta, the designer personally completes the [manual review sheet](templates/pre-beta.md) on each layout of the exact export. Run the Beta Submission Assistant, address every flag and repeat affected checks after corrections. Fly the boundaries and hazards in GreenKeeper, inspect colliders, open every tee camera and review every pin at maximum Stimp. Verify conditions and the scorecard. Watch the entire benchmark and play several rounds in GSPro.

Apply the same standard to every build, including AI-assisted work. Hold submission until the designer has reviewed the evidence and closed the checks. Confirm the latest community instructions. Beta feedback and volunteer human approval for publication are separate steps.

**Checkpoint** Every open issue is disclosed with its evidence and decision. Preserve the tested digest when packaging.

## 11. Archive and repeat

Store the editable sources, tool versions, permissions, reproducible export steps, candidate manifest and rollback procedure in a private archive. Restore into a clean workspace, compare digests and verify a representative hole. Keep local paths, keys and restricted content out of shared examples.

Convert each reusable lesson into an invented failing example, a corrected example and a statement of what the test cannot establish. Repeat the check on the next course.

**Checkpoint** The next builder can reproduce both the build and the evidence behind its release decision.
## After every review

Before starting the next course, look up the [lesson IDs](docs/lessons.md) for the affected phases. Add the applicable checks to the private handoff. Record new findings privately, then propose a general example for review. Record which checks caught a repeat issue and which ones missed it.
