# Contributing

Describe a defect, the check that missed it and a reproducible example. Include a failing control, a passing control and a limitation. Use invented layouts and measurements. Keep the core process tool-neutral and give optional tools a manual fallback.

Leave player and reviewer details, private URLs, auth material, local paths, screenshots, licensed lessons, binaries, imagery and course data out of commits and issues. A public photograph can inform observation without granting redistribution rights.

Review the staged diff and every filename. The ignore list is a guardrail. Never force-add local evidence. Run the tests in the README. Contributions should be original and cleared for sharing.
## Maintain the knowledge base

Start with the [lesson index](docs/lessons.md). Use the public issue template only for material cleared for public discussion. Keep original observations in a separate private workspace. If you cannot safely generalize a report, leave it private.

For a new lesson, add a stable ID and a field note that names the symptom, earlier blind spot, reproduction, correction and repeat check. Link the relevant phase or manual review step. Include a failing and passing example for automated checks. For new videos, confirm public listing and signed-out access, link to the original and record what to practice. Do not redistribute unlisted resources.

Run `python -B -m unittest discover -s tests -v` before proposing changes. The offline documentation checks cover relative links, lesson references and video URL consistency. They cannot prove a video is still public or a technique works in the simulator. Review both separately. Submit a pull request for human review.
