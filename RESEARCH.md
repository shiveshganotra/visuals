# What makes a visual worth a second look?

A repair clinic poster needs to catch the eye of someone riding past. The mechanic at the same clinic needs to spot which bikes are waiting for parts. The lettering that makes the poster memorable could make the repair queue harder to scan.

## Why Visuals has separate guides

The [four original design sources](skills/visuals/CREDITS.md) cover product patterns, palettes, composition, interface writing, motion and critique. They go especially deep on websites. The first version of Visuals relied on all four being installed and offered little guidance for print and presentations.

Visuals now includes a shared approach to art direction and review, plus a guide for each medium. The larger libraries remain optional for people who want their generators, examples or tooling.

## Five changes worth making across formats

| Design decision | What the sources add | How to test the result |
| --- | --- | --- |
| Explore composition before styling | The [Design Council](https://www.designcouncil.org.uk/resources/the-double-diamond/) describes developing alternatives and testing them at small scale. [Cooper Hewitt](https://www.cooperhewitt.org/2015/02/05/cooper-hewitt-to-present-special-exhibition-how-posters-work/) shows how scale, overlap, double meanings and type as image change what a poster says. | On an open brief, sketch two genuinely different arrangements with the same material. If swapping palettes makes them identical, try another structure. Skip exploration for a scoped fix. |
| Make grouping visible | [Nielsen Norman Group](https://www.nngroup.com/articles/gestalt-proximity/) explains how distance signals relationships. [IBM Design Language](https://www.ibm.com/design/language/layout/tips-and-techniques/) shows how a repeated measure gives a deliberate break its impact. | Temporarily hide the borders. Can readers still pair a value with its unit and find the next section? Restore boundaries where they convey real structure. |
| Choose type for the words | [Matthew Butterick](https://practicaltypography.com/typography-in-ten-minutes.html) treats size, line length and leading as interdependent. [Google Design](https://design.google/library/choosing-web-fonts-beginners-guide) distinguishes the demands of display and reading text. | Set the longest real title, a dense paragraph and the hardest number or name. Check line endings, accents, punctuation and digit alignment at delivery size. |
| Judge color in the composition | [Josef Albers's exercises](https://www.albersfoundation.org/alberses/teaching/interaction-of-color) show how neighboring colors change perception. [Datawrapper](https://www.datawrapper.de/blog/10-ways-to-use-fewer-colors-in-your-data-visualizations) shows how narrowing the range of hues can isolate a finding. | Try the accent on a thin line, a large filled area and a photograph. Retune its area or lightness when the wrong element dominates. Check contrast separately and preserve meaning without hue. |
| Keep interaction familiar where speed matters | [Tuch and colleagues](https://research.google/pubs/the-role-of-visual-complexity-and-prototypicality-regarding-first-impression-of-websites-working-towards-understanding-aesthetic-judgments/) found that familiar, less complex websites rated well on first impression. In [Google's Material studies](https://design.google/library/expressive-material-design-google-research), a prominent Send action helped people spot it, while an unconventional playlist hurt usability. | Test whether the user can still identify the next step. Put the expressive idea in the content, emphasis or transition when changing a familiar control makes the task harder. |

The two studies address different questions. A quick reaction to a website screenshot says little about expert use of a dense dashboard. Google's examples concern particular interfaces. Neither establishes a universal style. The tests here are practical adaptations. A designer's thumbnail review is only a prediction of what readers will notice.

## Where each format needs its own rules

### Dashboards and charts

Start with a decision and the comparison that could change it. [Tableau](https://help.tableau.com/current/blueprint/en-us/bp_visual_best_practices.htm) connects emphasis to interaction. The [UK Office for National Statistics](https://service-manual.ons.gov.uk/data-visualisation/chart-types/small-multiple-charts) recommends matching axes across comparable panels. A shop with more overdue repairs can still have a lower share of overdue work if it handles more tickets. Show the denominator and verify the filtered values.

### Apps and websites

[Android's adaptive layouts](https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts) give a concrete model for keeping a selection when two panes collapse into one. [GOV.UK](https://design-system.service.gov.uk/components/error-summary/) connects a form's error summary to the fields that need attention. For websites, [web.dev](https://web.dev/learn/design/picture-element/) shows how to change the crop on narrow screens. [IBM's photography guide](https://www.ibm.com/design/language/photography/tips-and-techniques/) adds viewpoint and rhythm across images. Test a real task and the hardest crop independently.

### Presentations

For a technical argument, pair a finding with evidence the audience can interpret on the slide. [Michael Alley's assertion-evidence approach](https://www.assertion-evidence.com/) is particularly useful here. A title card, demo or workshop prompt has a different job. Read the titles in sequence, then inspect the objects in [PowerPoint's reading order](https://support.microsoft.com/en-us/accessibility/powerpoint/make-your-powerpoint-presentations-accessible-to-people-with-disabilities). A projected talk and a deck people read alone may need different amounts of context.

### Posters and print

Choose the visual idea before fitting the details. A diagonal can imply motion. An enlarged letter can become the image. A repeated form can tie a series together. Combine [Cooper Hewitt's examples](https://www.cooperhewitt.org/2015/02/05/cooper-hewitt-to-present-special-exhibition-how-posters-work/) with [Carnegie Mellon's distance guidance for research posters](https://guides.library.cmu.edu/scienceposters/design). Check the subject from across the room and the details nearby. For print, confirm the printer's [bleed requirements](https://helpx.adobe.com/indesign/desktop/print/page-set-up-and-printer-marks/print-bleed-and-slug-areas.html) and [preflight the file](https://helpx.adobe.com/indesign/desktop/print/preflight/configure-and-use-the-preflight-panel.html).

### Diagrams, illustrations and graphics

[IBM's technical diagrams](https://www.ibm.com/design/language/infographics/technical-diagrams/design/) distinguish nodes and connectors. Its [illustration guidance](https://www.ibm.com/design/language/illustration/overview/) ties visual style to the concept being explained. In a routing diagram, trace the longest path and check what each arrow means. In an illustration, cover the caption and see whether the central relationship still reads. For complex web graphics, pair a short identification with a [useful text equivalent](https://www.w3.org/WAI/tutorials/images/complex/).

## Rules to keep conditional

- A website needs as many sections as the visitor has distinct questions. Taste and Hallmark count sections differently. A quota from either would force filler for a simple event page.
- An editorial poster can use an unusual typeface, a diagonal or a dense composition. Preserve legibility for the information the viewer needs to act on.
- A comfortable touch target and a conformance threshold serve different purposes. [WCAG 2.2 AA criterion 2.5.8](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) uses 24 by 24 CSS pixels with exceptions. Larger targets can be appropriate. Apply [web criteria](https://www.w3.org/TR/WCAG22/) to web content and check native, projected and printed work in their own settings.
- Keep specialist tools available separately. A self-contained guide can teach an approach to color and critique. It cannot reproduce a searchable palette database, a browser audit or a PowerPoint exporter by referencing their names.

## How to evaluate the next version

Give two versions of the skill the same source material and tools. Hide the version names and show the results in mixed order. Ask readers what caught their eye, what they would do next and which detail they remember. Record actual errors separately from visual preference. Try one dense operational brief, one expressive campaign and one small edit that must preserve an existing design. Repeat the comparison when changing a rule. The [five dashboard comparisons](README.md#five-dashboard-comparisons) illustrate visual changes. We did not run this reader study on them.
