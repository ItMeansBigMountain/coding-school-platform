# Algorithm Academy · school launch handoff

## What the website shows

- `/`: school introduction, a concrete linear-search example, how the student/teacher/family loop works, and a pilot FAQ. Enrollment is explicitly closed.
- `/classroom.html`: interactive browser-local sample. A learner can save example evidence, a simulated teacher can request a revision or approve it, and the parent view displays the learner reflection only after approval. The demo does not authorize real school roles, execute learner code, or send data to the school.
- The product and curriculum references are `PRODUCT_DIRECTION.md` and `CURRICULUM_SOURCE_OF_TRUTH.md`. `TEACHER_HIRING_LOCATION_PLAN.md` is background, not an approved offer or staffing commitment.

## Business Operator discussion

**Objective:** give Oyama a decision brief for the first pilot. Start by discussing the two interested prospective team members with Oyama; interest is not a hire or a public instructor listing.

Return the proposed learner segment, first course/outcome, session format and capacity, timing and price/refund terms, instructor roles and onboarding criteria, and one approved inquiry channel. Identify what needs privacy/safeguarding or local legal review before accepting learner or guardian information. Do not contact candidates or publish names, dates, pricing, payment links, or enrollment claims without Oyama’s approval. Engineering can then map the decisions to the public copy and design an intake path.

## Technical release and rollback

The canonical code is `ItMeansBigMountain/coding-school-platform`. `School website CI` builds one static export, runs the Python domain tests and Chromium browser checks against that exact export, and uploads `school-web-<SHA>` for 14 days. The old jobs probed a stale hostname and used obsolete deployment commands; their replacements do not publish production or assign a hosting alias.

A hosted review requires the existing Vercel project `coding-school-platform` to enforce login on the intended preview, and an authorized CI credential stored in a protected GitHub environment. Verify project identity and authorization independently, deploy the tested static artifact, then verify the immutable deployment URL denies anonymous access and works when signed in. Confirm the website and classroom marker match the intended commit. Do not treat an existing 200 alias as proof of this revision, use a public temporary site, or promote without Oyama’s hands-on review.

For this branch, rollback is to withhold merge/deployment. After a future approved release, redeploy the last verified artifact to the same environment via its release pipeline; do not move production aliases during preview rollback.
