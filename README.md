![Visuals. Design skills for dashboards, apps, and slides.](assets/visuals.png)

# Bringing a collection of multiple guides into one visual skill

Give **Visuals** a brief, a screenshot or a working project in Codex. It draws on four design skills and published research to help you decide what people should notice first. On a dashboard that might be an overdue repair. On a poster for the same shop, it might be the date of a free clinic.

[Install](#install) · [Try it](#try-it) · [Browse the guides](#where-it-helps) · [Compare five dashboards](#five-dashboard-comparisons) · [Source credits](#source-credits)

## Install

**In Codex**, paste this prompt to install the [Visuals skill](skills/visuals/SKILL.md).

```text
$skill-installer install https://github.com/shiveshganotra/visuals/tree/main/skills/visuals
```

**From a download**, extract [visuals-v1.0.0.zip](https://github.com/shiveshganotra/visuals/releases/download/v1.0.0/visuals-v1.0.0.zip) and copy the entire `visuals` folder to `~/.agents/skills/` for personal use or `.agents/skills/` for one project. In the repository ZIP, that folder is under `skills/`. Restart Codex if the skill doesn't appear.

The six built-in guides work on their own. The [setup guide](docs/setup.md) covers Windows, upgrades, troubleshooting and the optional tools for design and review.

## Try it

Paste this into Codex. No files are needed.

```text
Use $visuals to build a one-page dashboard for a repair shop.
Of 36 open repairs, 9 are overdue. Of those 9, 4 are waiting
for parts. Show the manager how many overdue repairs the team
can start today if parts are the only blocker. Label the data
as a sample and check the layout on a phone.
```

The manager should see **5 repairs ready to start**. The four waiting for parts already count toward the nine overdue repairs.

[Try more prompts or review an existing design](examples/README.md)

## Where it helps

| What you're making | What Visuals looks for |
| --- | --- |
| [Websites](skills/visuals/references/web.md) | A recognizable opening, a clear next step and image crops that still work on a phone. |
| [Apps](skills/visuals/references/apps.md) | Familiar navigation, clear selection and feedback, preserved work after errors and useful keyboard focus. |
| [Dashboards and charts](skills/visuals/references/data.md) | Comparable scales, readable labels and a way to act on the number that needs attention. |
| [Slide decks](skills/visuals/references/slides.md) | A sequence of supported points, legible evidence and editable PowerPoint elements where the tools allow. |
| [Posters and print](skills/visuals/references/posters.md) | A subject that reads across the room, details that reward a closer look and checks against the printer's specifications. |
| [Diagrams and graphics](skills/visuals/references/graphics.md) | Traceable paths, consistent symbols and illustrations that still communicate at their smallest size. |

## Five dashboard comparisons

Each example keeps the original layout and sample figures. The left side shows the public demo. The right side shows the same dashboard updated via Visuals. Select an image to inspect it at full size.

[Sales trends](#adminlte-4) · [Product performance](#flowbite) · [Web traffic](#tabler) · [Service monitoring](#uptime-kuma) · [Monthly spending](#actual-budget)

### AdminLTE 4

A legend identifies both curves. The labels on the July points show which series finished at 90 and which finished at 40.

[![AdminLTE 4 before and after, original on the left and updated via Visuals on the right](examples/dashboards/admin.png)](examples/dashboards/admin.png)

[AdminLTE 4](https://github.com/ColorlibHQ/AdminLTE) by ColorlibHQ · [Original screenshot](https://raw.githubusercontent.com/ColorlibHQ/AdminLTE/HEAD/.github/assets/dashboard-light.webp)

### Flowbite

The chart marks February 4, the only day sales beat the previous period. The product ranking stays beside it.

[![Flowbite before and after, original on the left and updated via Visuals on the right](examples/dashboards/flowbite.png)](examples/dashboards/flowbite.png)

[Flowbite](https://github.com/themesberg/flowbite-admin-dashboard) by Bergside Inc. · [Original screenshot](https://flowbite.s3.amazonaws.com/templates/flowbite-admin-dashboard/github/homepage.jpg)

### Tabler

Larger numbers distinguish the main metrics from their labels. The busiest bar shows the total of 99 across three traffic sources.

[![Tabler before and after, original on the left and updated via Visuals on the right](examples/dashboards/tabler.png)](examples/dashboards/tabler.png)

[Tabler](https://github.com/tabler/tabler) by The Tabler Authors · [Original screenshot](https://raw.githubusercontent.com/tabler/tabler/dev/shared/static/tabler-preview@2x.png)

### Uptime Kuma

Status icons and a count flag the two failed monitors. A dashed line marks the 138 ms daily average. The response curve is approximate because the screenshot omits the underlying readings.

[![Uptime Kuma before and after, original on the left and updated via Visuals on the right](examples/dashboards/kuma.png)](examples/dashboards/kuma.png)

[Uptime Kuma](https://github.com/louislam/uptime-kuma) by Louis Lam · [Original screenshot](https://user-images.githubusercontent.com/1336778/212262296-e6205815-ad62-488c-83ec-a5b0d0689f7c.jpg)

### Actual Budget

The October highlight continues into the table. Three bars compare spending with each month’s budget, using the totals shown below them.

[![Actual Budget before and after, original on the left and updated via Visuals on the right](examples/dashboards/budget.png)](examples/dashboards/budget.png)

[Actual Budget](https://actualbudget.org/) by James Long and the Actual contributors · [Original screenshot](https://actualbudget.org/img/homepage/actual-main-budget.webp)

These are independent design studies. The original projects retain their names and artwork. [Credits and license notices](examples/dashboards/NOTICES.txt) include the five projects, Tabler Icons and Inter.

## How it works

The [skill](skills/visuals/SKILL.md) reads the guides that fit the task. For an open brief, it compares different arrangements before polishing one. For a targeted edit, it works within the existing design. It checks the result at the intended size when a renderer is available and identifies what it couldn't verify.

## Source credits

The [Visuals workflow](skills/visuals/SKILL.md) combines ideas from the sources below into checks for each format. The four design projects are optional. Their tools, examples and libraries stay with the original projects.

| Source | What it informed |
| --- | --- |
| **Design skill** · [UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) by Next Level Builder | Choosing layouts, palettes and charts for a task |
| **Design skill** · [Taste Skill and Taste Copywriting](https://github.com/Leonxlnx/taste-skill) by Leonxlnx | Art direction, responsive composition and interface copy |
| **Design skill** · [Design Engineering](https://github.com/emilkowalski/skills) by Emil Kowalski | Feedback, focus and motion when an action changes or stops |
| **Design skill** · [Hallmark](https://github.com/Nutlope/hallmark) by Together AI and the Hallmark contributors | Reviewing layouts for generic choices and testing the result in a browser |
| **Writing** · Peter Yang’s [No AI Slop](https://github.com/petergyang/no-ai-slop) and Siqi Chen’s [Humanizer](https://github.com/blader/humanizer) | Clear labels, specific verbs and factual claims |
| **Composition** · [Design Council](https://www.designcouncil.org.uk/resources/the-double-diamond/), [IBM Design Language](https://www.ibm.com/design/language/layout/tips-and-techniques/) and [Nielsen Norman Group](https://www.nngroup.com/articles/gestalt-proximity/) | Exploring alternatives and using spacing to group related information |
| **Typography** · Matthew Butterick’s [Practical Typography](https://practicaltypography.com/typography-in-ten-minutes.html) and [Google Design](https://design.google/library/choosing-web-fonts-beginners-guide) | Choosing type for headings and body text, then testing line length and spacing |
| **Color** · Josef Albers’s [Interaction of Color](https://www.albersfoundation.org/alberses/teaching/interaction-of-color) | Checking how adjacent colors affect what stands out |
| **Interface research** · [Tuch and colleagues](https://research.google/pubs/the-role-of-visual-complexity-and-prototypicality-regarding-first-impression-of-websites-working-towards-understanding-aesthetic-judgments/) and [Google’s Material Design research](https://design.google/library/expressive-material-design-google-research) | Weighing first impressions against the ease of finding familiar controls |
| **Apps** · [Android Developers](https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts) and [GOV.UK Design System](https://design-system.service.gov.uk/components/error-summary/) | Preserving selections across screen sizes and helping people fix form errors |
| **Web imagery** · [web.dev](https://web.dev/learn/design/picture-element/) and [IBM Design Language photography](https://www.ibm.com/design/language/photography/tips-and-techniques/) | Keeping the subject visible when a crop changes |
| **Accessibility** · W3C’s [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [target size guidance](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) and [complex images tutorial](https://www.w3.org/WAI/tutorials/images/complex/) | Checking contrast, control sizes and text alternatives |
| **Data visualization** · [UK Office for National Statistics](https://service-manual.ons.gov.uk/data-visualisation/chart-types/small-multiple-charts), [Tableau](https://help.tableau.com/current/blueprint/en-us/bp_visual_best_practices.htm) and [Datawrapper](https://www.datawrapper.de/blog/10-ways-to-use-fewer-colors-in-your-data-visualizations) | Matching chart scales and drawing attention to the relevant comparison |
| **Slides** · Michael Alley’s [Assertion-Evidence](https://www.assertion-evidence.com/) and [Microsoft PowerPoint accessibility guidance](https://support.microsoft.com/en-us/accessibility/powerpoint/make-your-powerpoint-presentations-accessible-to-people-with-disabilities) | Supporting a claim with evidence and checking reading order |
| **Posters** · Cooper Hewitt’s [How Posters Work](https://www.cooperhewitt.org/2015/02/05/cooper-hewitt-to-present-special-exhibition-how-posters-work/) and [Carnegie Mellon University Libraries](https://guides.library.cmu.edu/scienceposters/design) | Testing what people can read at a distance and up close |
| **Print** · Adobe’s guides to [bleed](https://helpx.adobe.com/indesign/desktop/print/page-set-up-and-printer-marks/print-bleed-and-slug-areas.html) and [preflight](https://helpx.adobe.com/indesign/desktop/print/preflight/configure-and-use-the-preflight-panel.html) | Preparing a file for the printer |
| **Graphics** · IBM Design Language on [technical diagrams](https://www.ibm.com/design/language/infographics/technical-diagrams/design/) and [illustration](https://www.ibm.com/design/language/illustration/overview/) | Making connections easy to trace and choosing what to simplify |

[Research notes](RESEARCH.md) · [Project credits](skills/visuals/CREDITS.md) · [Third-party notices](skills/visuals/THIRD_PARTY_NOTICES.txt)

## Project

[Shivesh Ganotra](https://github.com/shiveshganotra) maintains Visuals. The [MIT license](LICENSE) covers the original work in this repository.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [Release history](CHANGELOG.md)
