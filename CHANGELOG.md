# Changelog

All notable changes to this project are documented here. This project adheres to [Semantic Versioning](https://semver.org/).

## [1.0.1] - 2026-05-24

### Fixed
- `gather_metrics.py`: empty/null `name:` is no longer stringified to the literal `"None"`, which had defeated the name-present verification gate.
- `gather_metrics.py`: the PyYAML-unavailable fallback parser now folds block scalars (`description: >`) instead of truncating multi-line descriptions to the indicator character. It now matches PyYAML's output.
- `gather_metrics.py`: a missing *closing* `---` frontmatter delimiter no longer folds the frontmatter into `body_word_count`; the body is reported as empty and a `CRITICAL` error is emitted instead.

## [1.0.0] - 2026-04-17

### Added
- Initial release: seven-dimension weighted rubric, severity-ranked issues, before/after improvement suggestions.
- `scripts/gather_metrics.py` mechanical-metrics collector.
- Reference rubric, output template, and troubleshooting guide.
- Sample evaluation reports across the full verdict range (EXCELLENT → NEEDS MAJOR REVISION).
