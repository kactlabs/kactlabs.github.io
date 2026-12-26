---
inclusion: fileMatch
fileMatchPattern: 'content/*.md'
---
# Reduce Image Workflow

Companion to the Cover Image Workflow (CIM). CIM handles the FIRST image in a
post (the cover). RI handles every OTHER image. RI never touches the cover
image.

## Trigger phrases

Run this workflow when the user says any of the following (case-insensitive),
e.g. "RI", "ri", "RIM", "rim":

- "RI" or "RIM" — shorthand for "reduce image" (the process described here)
- "Reduce the image size"
- "Shrink the other images"

When asked to reduce the image size of a post:

1. Find every image referenced in the post body, e.g.
   `![id](image/<post-folder>/<file>.png)`, in the order they appear.
   - The FIRST image is the cover image. SKIP it completely: do not
     optimize it, do not edit its link, do not delete it. The user runs CIM
     for that one.
   - Every image after the first is a target. If the post has only one
     image, there is nothing to do: tell the user and stop.
   - Also skip any image whose file is the post's `Cover:` image or that is
     already an `-opt.jpg`.

2. Optimize each target image with the repo script `optimize_image.py`:

   ```bash
   /opt/miniconda3/envs/test12/bin/python optimize_image.py content/image/<post-folder>/<file>.png
   ```

   This creates an optimized JPEG copy alongside the original with a `-opt`
   suffix, e.g. `<file>-opt.jpg` (default: max width 1200px, target under 300 KB).

3. Update the body reference of each target image to point to its optimized
   copy:

   ```
   ![id](image/<post-folder>/<file>.png)
   ->
   ![id](image/<post-folder>/<file>-opt.jpg)
   ```

4. Do NOT add, change or remove the `Cover:` field in the front matter, and
   do NOT change the first image's link.

5. Delete each original target image. RI does this itself, without asking
   the user to do it:

   ```bash
   rm content/image/<post-folder>/<file>.png
   ```

   Only the `-opt.jpg` files are kept. Run this only after step 3 is done
   and each `-opt.jpg` file exists. Before deleting each file, grep
   `content/` to confirm no other post (and no `Cover:` field) still
   references the original. If one does, skip that delete and tell the user.

## Notes

- Typical flow: run CIM once for the first image, then RI for the rest.
- `optimize_image.py` accepts optional flags: `--output PATH`, `--max-width`,
  `--max-kb`, `--suffix`.
- Treat "RI" as a trigger only when it stands alone as a message or is
  followed by a post path.
- Keep a blank line between the front matter and the first body line.
