# PDF Form Proof

Fill a fillable PDF form, then prove every value actually shows on the page.

Made by [Compass Outlaw](https://compass-outlaw.org/nonprofit-data/?utm_source=claude_directory&utm_medium=referral&utm_campaign=pdf_form_proof&utm_content=readme_top), systems architecture and design for nonprofits and social-impact organizations.

A PDF can hold a value in its data while the page a person sees, prints, or
uploads shows nothing, or shows it cut off. Most form filling stops at "the
field was set." This skill keeps going: Claude draws the finished page as a
picture, reads the picture, and compares it with what was typed.

## What you get

1. A list of the form's exact field names, including what checks each box.
2. A new, filled PDF. Your original is never changed. If any field name is
   not in the form, nothing is written and Claude tells you which name.
3. A short proof table: each value marked VISIBLE, CUT OFF, or NOT VISIBLE, plus a
   SHA-256 fingerprint (a code that identifies that exact file).

## How to use it

Attach a fillable PDF and say, for example:

- "List the fields in this form."
- "Fill this form with these values and prove each one shows on the page."
- "This filled form looks blank. Check whether the values are visible."

## What it runs, sends and fetches

This plugin is one written instruction file. It has no server, no hooks and no
bundled scripts, and it fetches nothing from the internet. Claude does the work with the code
tools already in your session, so code execution must be turned on. It uses
the Python library pypdf and the Poppler page renderer. If
either one is missing, Claude says so and stops.

The plugin sends your file to no outside service. Claude itself reads the form
and the page picture as part of your conversation, under your own Claude
account's data settings.

## Privacy

[Privacy policy](https://github.com/EssenceAlignment/pdf-form-proof/blob/directory-skill-only/directory-plugin/PRIVACY.md)

## Limits

- Fillable (AcroForm) PDFs only. Flat or scanned pages and XFA-only forms are
  detected and not filled.
- No signatures.
- It proves that values show, not that they are correct.
- It does not give legal, tax, or benefits advice.

## Who made this

Compass Outlaw designs and builds the systems small nonprofits and
social-impact organizations run on: grant, intake and consent forms filled
once and proven, case notes carried into funder reports, and a kept trail.
[See how we work with nonprofits](https://compass-outlaw.org/nonprofit-data/?utm_source=claude_directory&utm_medium=referral&utm_campaign=pdf_form_proof&utm_content=readme_who).

## Support and license

Questions: [open an issue](https://github.com/EssenceAlignment/pdf-form-proof/issues)

MIT license, copyright Eric Brakebill-Jones. [Full license text](https://github.com/EssenceAlignment/pdf-form-proof/blob/main/LICENSE)
