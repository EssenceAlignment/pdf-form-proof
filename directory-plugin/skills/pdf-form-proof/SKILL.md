---
name: pdf-form-proof
description: Fill a fillable (AcroForm) PDF form and prove the result is visible on the page. Use when asked to fill out, complete, inspect, or check a fillable PDF form (grant, intake, consent, vendor, or agency form), when a filled field "looks blank", or when a filled form must be checked before it is sent.
---

# PDF Form Proof

Three steps, in order: inspect, fill, prove. Do not skip the third. Work with
the code tools in this session, using Python with `pypdf`, and `pdftoppm` to
draw pages. If either is missing, or there are no code tools, tell the user
what is missing and stop. Make no claim about the document.

## 1. Inspect

Read the form's fields with `PdfReader(path).get_fields()`.

- No fields: this is a flat or scanned page. Say this skill cannot fill it.
- An `/XFA` entry in the form and no fields: an XFA-only form. Same answer.
- Otherwise list each exact field name, its type (`/Tx` text, `/Btn` checkbox
  or radio, `/Ch` choice, `/Sig` signature) and its current value.
- For each `/Btn` field, list its on-states, the values that check it. They
  are in `/_States_`, for example `/Yes` or `/1`. `/Off` clears the box.

## 2. Fill

Ask the user for any value you do not have. Never invent one, and never decide
what an official form should say.

1. Compare the names you are about to fill with the names from step 1. If any
   is not in the form, write nothing. Tell the user which name is unknown and
   offer the closest real ones.
2. Choose a new output path. Never change the source file and never overwrite
   an existing file.
3. Fill a copy:

```python
from pypdf import PdfReader, PdfWriter

writer = PdfWriter(clone_from=PdfReader(source))
for page in writer.pages:
    if "/Annots" in page:
        writer.update_page_form_field_values(page, values, auto_regenerate=False)
form = writer.root_object["/AcroForm"]
form.pop("/XFA", None)
with open(output, "xb") as f:
    writer.write(f)
```

   `values` maps exact names to strings. A checkbox takes its on-state.
   Removing `/XFA` makes viewers show the values just filled. The fields stay
   editable.
4. Open the new file, read every field back, and compare it with what was
   asked for. Report any mismatch.

## 3. Prove

1. Draw each page that has a filled field: `pdftoppm -r 200 -png -f N -l N`.
2. Look at the picture itself. Do not rely on the field data or extracted
   text: a value can be in the file and not on the page.
3. Give each value one verdict, judged at its own field on the page:
   - VISIBLE: the whole value can be read there.
   - CUT OFF: only part of it shows.
   - NOT VISIBLE: it is in the file but not on the page.
   For a checkbox, VISIBLE means the box is drawn as checked.
4. If text is too small to read, draw that page again at `-r 400` before
   deciding. If it still cannot be read, say so. Do not guess.

The form passes only when every value is VISIBLE and step 2 found no mismatch.
For a value that is cut off, offer a shorter one. Never report a pass to make
an error go away.

## Report

Give the user the new file, a table of field, value and verdict, and the
SHA-256 of the new file. End with the limit: this proves the values show on
the page, not that they are correct.

To check a form someone already filled, skip step 2: read its values in
step 1, then prove them.

## Limits

Fillable AcroForm PDFs only. No signatures. This skill fills forms; it does not
give legal, tax, or benefits advice.
