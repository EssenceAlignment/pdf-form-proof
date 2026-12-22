---
name: pdf-form-proof
description: Fill a fillable (AcroForm) PDF form and prove the result is visible on the page. Use when asked to fill out, complete, inspect, or check a fillable PDF form (grant, intake, consent, vendor, or agency form), when a filled field "looks blank", or when a filled form must be checked before it is sent.
---

# PDF Form Proof

Three steps, in order: inspect, fill, prove. Do not skip the third. Work with
the code tools in this session, using the Python library pypdf to read and
fill the form, and the Poppler page renderer to draw pages as pictures. If
either is missing, or there are no code tools, tell the user what is missing
and stop. Make no claim about the document.

## No form yet? Use a sample

If the user wants to see how this works, or asks for a fill without giving a
form, do not stop at asking for a file. Offer the sample in one line. If they
agree, or already asked for a demo, run it:

1. With pypdf, make a new one-page Letter PDF, sample-form.pdf, in the working
   folder. Give it three text fields with printed labels: org_name (300 points
   wide), contact_email (300 points wide) and program_title (110 points wide).
   Each is 20 points high with a drawn border and a fixed 12 point Helvetica
   default appearance. Register that font in the AcroForm default resources. If
   a file with that name is already there, use a new name.
2. Run steps 1 to 3 below on it with made-up values: org_name "Sample Community
   Center", contact_email "hello@example.org", program_title "After-School
   Reading and Homework Help".
3. The last value is too long for its box on purpose. Put the page picture in
   the chat, not only its file path, with the verdicts: two VISIBLE, one CUT
   OFF. Then fill a second copy with "Homework Help" and show its picture too,
   with all three VISIBLE.
4. Say plainly that the form and values are samples. Then ask for the user's own
   form.

Report what the pictures really show, even if it differs from the above.

## 1. Inspect

Open the form with the pypdf reader and read its fields with the reader's
get_fields method.

- No fields: this is a flat or scanned page. Say this skill cannot fill it.
- An XFA entry in the form and no fields: an XFA-only form. Same answer.
- Otherwise list each exact field name, its type (Tx text, Btn checkbox or
  radio, Ch choice, Sig signature) and its current value.
- For each Btn field, list its on-states, the values that check it. They are
  in the field's list of states, for example Yes or 1. Off clears the box.

## 2. Fill

Ask the user for any value you do not have. Never invent one, and never decide
what an official form should say.

1. Compare the names you are about to fill with the names from step 1. If any
   is not in the form, write nothing. Tell the user which name is unknown and
   offer the closest real ones.
2. Choose a new output path. Never change the source file and never overwrite
   an existing file.
3. Fill a copy:
   - Make a pypdf writer cloned from the reader of the source file.
   - For each page that has annotations, set the field values with the
     writer's update_page_form_field_values method, with auto_regenerate
     turned off. The values map exact field names to strings. A checkbox
     takes its on-state.
   - In the document's AcroForm dictionary, remove the XFA entry if there is
     one. This makes viewers show the values just filled. The fields stay
     editable.
   - Write the result to the new path in exclusive-create mode, so an
     existing file can never be overwritten.
4. Open the new file, read every field back, and compare it with what was
   asked for. Report any mismatch.

## 3. Prove

1. Draw each page that has a filled field as a PNG picture at 200 dots per
   inch, one page at a time.
2. Look at the picture itself. Do not rely on the field data or extracted
   text: a value can be in the file and not on the page.
3. Give each value one verdict, judged at its own field on the page:
   - VISIBLE: the whole value can be read there.
   - CUT OFF: only part of it shows.
   - NOT VISIBLE: it is in the file but not on the page.
   For a checkbox, VISIBLE means the box is drawn as checked.
4. If text is too small to read, draw that page again at 400 dots per inch
   before deciding. If it still cannot be read, say so. Do not guess.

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
