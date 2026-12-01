# Explainer format

Disclosed reference for [`see-it-through`](SKILL.md), read before writing step 3's explainer.

Send the user the **explainer**, in plain language, under these headings, in order. Say each thing once. Under auto approve, mark it auto-approved and still include every heading.

- **The problem:** what a user sees today, who hits it and how often (observed or estimated; no reports means unknown, not rare), why it matters, and your reproduction, with its capture when it has one; for a feature, what's missing today. When the user asked for the change, open with their words.
- **Why it happens:** the cause, in plain terms; for a feature, what stands in the way today. Leave this heading out for a feature when nothing does.
- **What changes:** what the user will see or be able to check when it's done, what's out of scope, the decisions the grill settled, marking those they left to you, and the assumptions it stated, for this approval to cover. A decision the `grill-me` skill would put to them that opened after the grill is asked here, with a recommendation a plain approval accepts.
- **The approach:** the tier with its reason, what changes in the code and where, how you'll prove it, including any `make-verifiable` work and which checks ship with the change or stay as evidence, as the `make-verifiable` skill's [tests.md](../make-verifiable/tests.md) says, what it costs to ship and keep and why that's worth the reach and harm under The problem, and the failure-check entries a reviewer would care about.
- **Alternatives weighed:** every strong alternative, [design.md](design.md)'s structural option among them whenever a credible one exists, and any point the second look raised that wasn't adopted, each with why it lost.
- **What a reviewer may ask:** each likely question, with its answer.

## A choice

When the second look holds a point, the user is choosing between two approaches, and the explainer opens by saying so. **The problem** and **Why it happens** stay. In place of **What changes**, **The approach** and **Alternatives weighed**:

- **Approach A**, then **Approach B**, one after the other and not as a table: who backs it, what the user will see or be able to check when it's done, what changes in the code and where, how you'll prove it, what it costs to ship and keep, and its main risk. Write each fully enough to build from.
- **Where they disagree:** the point the split turns on, what each side showed, and what was checked or couldn't be.
- **Recommendation:** the one you'd build and why, and what would make the other the better pick. Weigh the two afresh when the back-and-forth turned one down on cost or risk and not on a fact it checked.
- **Alternatives both set aside:** as Alternatives weighed.
- **What a reviewer may ask:** as above.
- **How to answer:** what a plain approval builds, and how to pick the other; then the decisions, as What changes gives them.
