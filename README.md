# Course Build Playbook

> **Work in progress (WIP)** — The workflow and checks are still being tested. Try them on a copy of one hole first, keep a verified backup, and review the result in game before applying changes across a course.

A field guide for building and checking golf simulator courses. Start with a real shot, follow the ball through the scene, then test what happens when it lands. A clean overhead map can still hide a branch in the launch window or a gap under a bridge.

This independent working draft focuses on GSPro workflows. Use it by hand, with scripts or with an assistant. No model account, social search service or simulator asset is included or required to read it.

**[Read the complete 12-phase playbook](COURSE_BUILD_PLAYBOOK.md)** from workspace setup and terrain alignment through playable testing, handoff and recovery.

## Learning library

- [Find a problem by symptom](docs/lessons.md) and see how to catch it on your next build.

- [Video field guide](docs/videos.md) with 60 public lessons and exercises
- [Troubleshooting from course reviews](docs/field-notes.md) with reproduction steps and controls
- [Designer pre-beta checklist](templates/pre-beta.md) for each layout

[Propose a reusable lesson](https://github.com/culturata/gsp-course-build-ai-playbook/issues/new?template=lesson.md) using a synthetic example. Keep course files and reviewer details private.

## First session

1. Follow the [build guide](docs/build.md) for a single hole. Pick a hole with a crossing or a tight tee shot.
2. Copy the [review log](templates/review.csv) and [handoff](templates/handoff.md) into a private workspace outside this repository.
3. Reproduce a fault on an unchanged copy. Change one thing on a second copy and repeat the original test. Preserve both results.
4. Expand coverage to every layout. Keep human reviews separate from automated measurements.

## Run the example

Use Python 3.10 or later from the repository root. The tests use invented numbers. They need no network or simulator.

~~~sh
python -m unittest discover -s tests -v
python tools/check_card.py path/to/private-card.tsv
~~~

The checker expects a tab-separated table with a tee label followed by columns 1 through 9, OUT, an optional spacer, 10 through 18, IN and TOTAL. It flags inconsistent arithmetic, including zero subtotals on populated nines. It cannot verify real distances, omitted tees, printed cards or gameplay. Exit code 0 means the supplied arithmetic checks passed. Exit code 1 means inspect the findings. Exit code 2 means the input could not be evaluated.

See [contribution guidance](CONTRIBUTING.md). See the [MIT license](LICENSE).
