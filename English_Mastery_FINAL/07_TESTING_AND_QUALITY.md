# TESTING & QUALITY STRATEGY

## 1. Backend tests
- Model constraints, uniqueness, deletion rules.
- Serializer validation.
- Authentication, CSRF, role and object isolation.
- Prerequisite cycle detection.
- Content status/publication/version immutability.
- Exercise schema validation and objective grading.
- Answer-key non-disclosure.
- Attempt immutability and retake history.
- Mastery calculation and model versioning.
- Review scheduler deterministic behavior.
- Assessment blueprint/scoring.
- Media upload validation and consent.
- API pagination and filtering.
- Backup/restore integration checks where feasible.

## 2. Frontend tests
- Components and form validation.
- Loading/empty/error/success/permission states.
- Audio controls and fallback.
- Recorder permission/denial/unsupported browser.
- Autosave and draft recovery.
- Keyboard navigation and accessible labels.
- Responsive critical flows.
- No answer key in network-facing learner state.

## 3. E2E journeys
1. Register/login.
2. Choose zero-start.
3. Open Pre-A1 lesson.
4. Complete exercise, submit and see explanation.
5. Resume lesson after reload.
6. Complete lesson and receive review item.
7. Review vocabulary and update schedule.
8. Take placement diagnostic and see per-skill recommendation.
9. Submit writing and create revision.
10. Record speaking with consent; delete recording.
11. Complete listening with transcript reveal.
12. View progress and weak areas.
13. Admin drafts lesson, adds exercise, validates, reviews and publishes.
14. Learner cannot access draft.
15. User A cannot access User B data.
16. Disable AI and verify all core workflows remain functional.

## 4. Quality gates
- No critical failing test.
- No known data-loss/security defect.
- Clean database migrations succeed.
- Restore from backup verified.
- No answer leakage.
- Content rights verified.
- Accessibility baseline passes.
- No critical browser/server console errors.
- Performance: pagination, no severe N+1, lazy media.
- Documentation and changelog updated.

## 5. Commands (adapt to repo)
Backend:
```bash
python -m venv .venv
# activate environment
pip install -r requirements.txt  # or project pyproject workflow
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py migrate
pytest
```
Frontend:
```bash
pnpm install
pnpm lint
pnpm typecheck
pnpm test
pnpm build
```
E2E:
```bash
pnpm playwright test
```
Do not report a command as passed unless actually executed.
