# Using the four source skills with the research guides

Use this workflow for new designs, substantial refreshes and comparative reviews. For a small fix, choose only the relevant checks. Keep the user's scope and product conventions. Use local tools on trusted work. Do not send private briefs, renderings or data to external services.

## Locate the sources

Run [scripts/sources.py](../scripts/sources.py) with Python 3 from this skill's folder, or inspect sibling skill directories directly. The script reports local paths without installing anything. Use the matching installed SKILL.md and relevant references in each trusted directory. Resolve script paths from the named directory. Check that a tool is available before invoking it. State any missing capability that affects the result.

## When working from the core package

Use the following checks even if no companion is installed.

| Design source | Decision to make |
| --- | --- |
| UI/UX Pro Max | Choose the layout that suits the task. Preserve the existing type scale and color roles when available. Test legibility, focus and relevant device sizes. For a comparison, use a common scale and label the unit. |
| Taste | Find a subject that could only come from this brief. Give it a clear place in the composition. Try the narrowest crop and longest real label before polishing. Cut copy that repeats the image or control. |
| Emil Kowalski | Align small details by eye. For a control, test the pressed, pending, success and failure states that apply. Interrupt an action and check where focus returns. Keep the result clear with motion disabled. |
| Hallmark | Cover the decorative treatment. Can the reader still tell what this is and where to begin? Check whether a repeated block earns its space. Rework the weakest view and inspect the result again. |

## When the source tools are available

1. **UI/UX Pro Max**. For an interface, use `python3 scripts/search.py "<generic product and task>" --design-system` or a focused `--domain chart`, `--domain ux` or `--stack` search. Use the actual implementation stack. Keep supported recommendations that fit the product. Verify contrast, keyboard access and touch targets with its quick reference. For static work draw on its color, typography and chart references.
2. **Taste and Taste Copywriting**. Identify the piece of content unique to this brief. For a new web composition use `node scripts/style.mjs dashboard "<generic task>" --media data` or the appropriate site kind. Consult the selected guide. For an existing app retain familiar navigation and shortcuts. Set real copy in the design early and name actions by their effect.
3. **Emil Kowalski**. Check visual weight and alignment. On interactive work, follow the actual trigger through feedback, interruption, focus return and reduced motion. If relevant use the installed specialist skills for gestures, mobile controls, animation or layout shifts. Do not add decorative motion to frequent actions.
4. **Hallmark**. Ask what makes this specific composition recognizable. For a work tool use the app-screen section of `references/flow.md`. Respect existing designs. For a critique or a scoped edit, inspect only the requested area. Keep theme draws, website section counts, stamps and marketing conventions out of unrelated media.

## Apply the research

Read the medium guide selected in SKILL.md. Compare two structurally different ideas when the brief is open. For a dashboard, compare an overview organized around the subject with one organized around the next decision. Trace one value from source to label and action. For other formats vary scale, grouping or image treatment and check what survives at the intended distance. A distinctive choice should help convey the subject or action.

## Verify and compare

For local dashboard work with the companions installed, use Taste's `node scripts/look.mjs "<trusted HTML file>" --kind dashboard` and Hallmark's `node scripts/sloplint.mjs "<trusted HTML file>" --render --scope app` with the paths resolved from their source folders. Run in a scratch project for reviews. Choose the matching kind and scope for other web work. Inspect rendered output, reproduce reported issues, fix real defects and explain any consequential exceptions. Use the native export and rendering tools for other formats.

When comparing versions, keep the baseline intact. Match records, viewport, zoom, browser, font loading, scroll position and filter state. Check narrow and wide screens. Record a small set of tasks and observable outcomes before grading. Distinguish absent features from extra interactions and partially visible text from a complete control. Report regressions as well as gains. These checks do not measure user preference, time saved or causality.
