# What a clean scan can miss

**Work in progress.** These checks grew out of hands-on course reviews. They are practical techniques, not official submission requirements. Use the current tool documentation and local rules for your course. Record the exact export and test conditions with each observation.

Start with a symptom. Reproduce it on an unchanged copy. Save the camera, heading, time of day and ball position. Change one thing. Test the same spot again and test a neighboring area that should have stayed unchanged.

## The aerial looks convincing but the shots feel wrong

A good alignment at one point can hide rotation across the property. Compare true north with grid north. Check units and the origin before shifting a drawing. Choose independent controls near opposite corners and in the center. Hold one point back for validation. Compare flat tee pads, bunker bowls and green shoulders with the elevation model. Shadows and seasonal turf color can pull an image match toward the wrong edge.

If several holes are offset in the same direction, inspect registration before moving individual objects. Reproject every dependent layer together on a copy. Confirm the routing and nine order with a dated scorecard. Equal totals can hide completely different holes.

## A clear tee still feels impossible

A trunk-distance test misses a canopy crossing the intended shot. A camera check can miss a branch farther downrange. Keep four results separate.

1. Inspect the tee surface itself. Sample grade across the usable pad and its perimeter. Look for an artificial trench behind the markers. Check crown overhang at both ends of the tee.
2. Open every enabled tee camera, including forward, junior and short-course starts. Check the ball, aim, flag, yardage and any flanking obstruction. Inspect all pin days.
3. Model a range of carries and launch heights appropriate to the hole. On a dogleg aim at a playable landing area. Include straight shots and ordinary curves in each direction. Record the first possible contact along the full flight, including the tree ID, distance, height and uncertainty. A broad crown envelope can overstate collisions.
4. Compare the obstruction with current aerial, height data and side views. Test representative shots in game. Ask the designer about genuine trees. Keep the original if evidence conflicts.

**Control** Check a known open start and an intentionally blocked test line on a disposable copy. Record automatic flyover clipping separately from the player's view and ball contact.

## The fairway has a dark hairline or a kink

Inspect the fairway, blend ribbon and rough as three related surfaces. With the same lighting, compare edge vertex colors, normals and material settings across the seam. If edges disagree in plan, smooth the shared curve and move corresponding vertices together. Preserve the ribbon width. Recheck the lie on each side. Moving only the fairway can expose a crack.

After a redraw, update grass masks and retest the entire old footprint. A tuft rooted in rough can still reach the fairway or path. Inspect blade width at low angles. Align mowing with the intended shot corridor, including a turn in the fairway. Check both directions in low sun.

**Lie check** Drop comparable balls on either side and record the displayed lie, carry and rollout. Tall visual rough and the simulator's lie penalty are separate decisions. Document any deliberate substitution and obtain approval before changing play.

## A cart path or bunker looks wrong from above

Dry mown turf can resemble pavement. Trace the path centerline through the questionable section and sample widths perpendicular to it. Check forks, tight bends, dead ends and the underside of tree cover. Preserve islands inside loops. Join real continuous paths and verify the material remains continuous across the intersection.

Walk each driveway from garage apron to road. Check both elevation and plan view at the curb. Distinguish a genuine planting strip from an unfinished connection. Verify the roof and doorway scale against the footprint and check exposed foundations from the low side.

For bunkers, compare sand edge, lip and face independently. Look for a narrow spike, a missing section, an accidental turf island or a reverse-facing triangle. Inspect from inside the sand and across the green. Hit a shot from the repaired face.

**Related lessons** [Drawing](videos.md#draw-two-connected-holes) and [crossings and sand](videos.md#shape-the-sand-and-crossings).

## A bridge passes every vertical drop but has a black hole beneath it

A top-down ray stops at the deck. It cannot establish the condition of the bank below. Save views looking under each end from both banks. Check the approach along the center, wheel tracks and both edges in both directions. Compare the top visible face with the first collidable surface.

On a test copy repair the bank or ramp where it actually fails. A broad hidden floor can protrude through the deck or catch a ball beside it. Inspect the underside again and roll a ball slowly across the side transition. A straight roll cannot close a sideways-catch report.

| Observation | Next test | Evidence to retain |
| --- | --- | --- |
| A scan reports a gap | Profile both faces across and along the seam | Surface names, coordinates, opening width and step height |
| A visible line has continuous support | Test overlapping faces, normals and material mismatch | Matched close-ups and collision inspection |
| A profile never completed | Resample locally and inspect the actual spot | Mark unresolved until measured |
| A repaired area disappears from a report | Match by location and surfaces even if the report renumbers areas | Before and after sections plus a neighboring control |

Run the separate ground scan even when the main submission check is clear. Prioritize dry landing zones, paths, ramps and playable banks. Keep an inventory of incomplete profiles alongside confirmed defects.

## The pond looks like a cutout or the creek flashes blue

Look across the water from ankle height. Separate the bed, bank, water surface, grass mask and penalty line. Check the bed extends to both banks and carries the intended material and color data through crossings. Inspect adjacent lakes at different levels for a higher water plane covering a lower one.

When a pond shrinks, rebuild the newly dry ground and smooth the former bank. Cut the new edge into the ground mesh. Overlaid faces can flicker or leave a lip. Fade three-dimensional grass across the dry transition where references support it. Inspect the blades at the waterline. Keep actual channel openings and avoid a continuous ring of identical reeds.

After a change revisit nearby stakes, drop areas, paths, bank planting and tree bases. Ask for a ruling before changing a boundary. Inspect both reflections and the dry bank from the opposite side.

## A line looks tidy but gives the wrong ruling

Follow every segment in the loaded layout. Compare the long miss behind the green and the miss from the neighboring hole. A fence, house, road or grove alone does not establish white out of bounds or a red penalty area. A dry area can be marked red. A local crossing rule may differ from a rule about where a ball finishes.

Test a near-side control, an entry from each relevant direction and a ball finishing well beyond the line. Use normal play for penalties and relief. Placed balls establish a position or lie only. Preserve the entry point, final position, available menu options and resulting drop.

Dense lines deserve review. Preserve turns, stake transitions and elevations. Compare candidate and original segments along their full lengths and sample rulings on both sides. Never simplify to meet a point quota.

## The trees go black or the frame rate falls

Use the same tree in sunlight and shade. Move toward it and away again while watching the change between the full model and distant billboard. Check tint, silhouette and shadows separately. Inspect ground contact on the downhill side of the trunk. Avoid painting a second dark ring on top of existing ground treatment.

Use the supported vegetation editor on a private copy. Save a baseline view and compare one vegetation group at a time. Before disabling collision on distant scenery, account for neighboring holes, reachable misses and alternate layouts. Keep visible trees unchanged during a performance experiment.

Run baseline, candidate, candidate, baseline under the same resolution, refresh, graphics, vegetation, camera route and display adapter. Log per-hole averages and lows, CPU and GPU load, display changes and competing jobs. Check an unaffected hole too. If a virtual display replaces the physical one or monitoring drops out, label the run diagnostic. Avoid attributing a gain to a single change when several were made.

## A clean card or preview belongs to yesterday's build

Compare every enabled tee and every layout against full-precision distances. Check both nines and the total independently. A correct total can hide an empty back-nine field. Sum source distances before rounding and check how each display rounds individual holes. Do not move markers to reconcile a display-only difference.

Review typed descriptions and both unit systems. Reopen the exact saved candidate. Verify the rendered card and refresh tee, approach and pin images after visible changes. Check that alternate layouts did not inherit a frame from a different nine. Benchmark the same candidate whose files you plan to distribute.

Use the [pre-beta review sheet](../templates/pre-beta.md) before asking anyone else to play.

## Every check passes and the course still looks wrong

A benchmark scores well, but a branch fills the forward tee view. The designer watched the main flight and skipped the second camera. Open each camera beside every enabled tee set in GreenKeeper and compare the reviewed starts with the export. If 35 of 36 were viewed, leave the review open. Retest the affected views and shot windows after a change.

For a second example, a path can look continuous while its collider is missing. Fly the same stretch with Collider Inspector on. Most playable surfaces should show pink mesh colliders. Expect green on tree trunks and limbs and blue spheres for leaves. Some objects can be yellow. Check their intended role. Treat red as a missing collider physics warning and investigate every green non-tree. Identify the object, verify the mesh and physics material, then test contact. Keep intentionally unreachable scenery visual-only where supported by evidence. Never dismiss an unexplained warning. Log the location and compare a known good section. A color alone cannot establish how the ball will roll.

A check proves only what it measured. Give every result one of these labels and never describe it with a stronger one.

| Label | Meaning |
| --- | --- |
| Written | The change is in a file |
| Built | The export finished without errors |
| Checked | A named check passed on that exact build |
| Seen | Someone looked at that build in the simulator from where a player stands |
| Played | A person hit shots there |

Before relying on a check, plant a known fault on a disposable copy and confirm that the check finds it. Run it on a clean area too, where it should report nothing. A script that matches objects by name should stop when the count differs from the expected one. Count the finished outputs instead of the commands that ran.

If a mark in a picture is unexplained, inspect it close up before giving it a name. A dark sliver at the foot of a wall could be grass, a shadow or a spike of ground. After any repair, repeat every check that covers the area it touched.

## New water reflects the wrong place

Water copied from another part of the course can keep the reflection source of the original. A creek may then look flat olive or change color abruptly between pieces, even though its shape is correct.

List every water surface with its reflection probe and the distance between them. Give new water a probe near its own location. Connected pieces of one creek may need to share a probe so the color stays continuous. Review box projection as well, because a small box can give each piece a different result.

**Control** Compare the new water with an untouched lake under the same light. Pictures rendered in batch mode may leave out real-time reflections, so confirm that the probe was drawn before judging color from one. Make the final comparison in the simulator.

## A thin strip splits the water

Separate water outlines can meet along a shared line and leave a gap too narrow to notice from above. Look for one where a penalty line and an out-of-bounds line run side by side.

Join the water outlines on a copy and list the narrow gaps between them. Compare each gap with the aerial and keep real islands and crossings. Close an accidental gap in the water without moving a rule line.

**Ruling check** Closing the gap can leave a band of water that is in bounds and outside the penalty area. Measure any such band and play a ball into it. A continuous surface does not establish a correct ruling.

## A level tee sits in a bowl

A slope test can pass on a tee that was flattened too low. This can happen when the tee outline reaches onto a bank and the leveling tool settles on a height below the real pad.

For each tee compare the height of the usable pad with the ground just outside it on every side. Investigate a tee that is lower than its surroundings all the way round. Compare it with the elevation data and a ground photograph, since a few real tees do sit low. Rebuild an accidental bowl at the height of the original plateau, then recheck the slope, the surround and the marker positions.

**Control** Use one tee known to be raised and one test tee lowered on a disposable copy.

## The survey is older than the course

Precise elevation data can describe ground that was later rebuilt. Record the capture date of the elevation data and the imagery separately. Compare both with the opening date and any renovation, including the source used by a terrain service.

If the survey came first, look for greens, bunkers and tees that appear in recent imagery but have no matching shape in the elevation. Find a newer survey or mark the affected holes as estimated. Do not shift a drawing to fit ground that has since changed.

## The course crashes when it is selected

A layout file can be valid text and still stop the simulator. Null values where the simulator expects a list or a position are one confirmed cause. Holes that a short layout does not use are a likely place to find them.

Work on a copy of the layout file. Compare it with one from a course that loads, field by field. Where the simulator expects a list, use an empty list instead of null. Look at hazards, tees and pins on unused holes first. A layout may also need an out-of-bounds line before it will load.

**Control** Load a known working course first, then the candidate. Record the simulator version because this behavior can change.

## The update still delivers the old build

A submission form can keep the previous layout file, download link or uploaded package when only one of them is replaced. A typed version number may also fail to save.

Replace every item that belongs to the build. Save, reopen the form and read each value back. Compare the digest shown by the service with the digest of the package you tested. Stop before submitting if any value differs, since a repeated submission can send testers another notice.
