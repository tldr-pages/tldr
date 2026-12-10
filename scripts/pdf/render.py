#!/usr/bin/env python3
# SPDX-License-Identifier: MIT

"""
A Python script to generate a single PDF document with all the `tldr` pages. It works by generating
intermediate HTML files from existing md files using Python-markdown, applying desired formatting
through CSS, and finally rendering them as PDF. There is no LaTeX dependency for generating the PDF.

Laying out a large book takes a long time and WeasyPrint only uses one CPU core. Large books are
therefore split into chunks of consecutive pages that are rendered in parallel and merged back into
a single PDF (including the bookmarks) afterwards.
"""

import os
import sys
import glob
import math
import markdown
import argparse
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime
from io import BytesIO

from pypdf import PdfReader, PdfWriter
from pypdf.generic import Fit
from weasyprint import CSS, HTML

PAGE_BREAK = '<p style="page-break-before: always" ></p>'

# Only split the book if every chunk gets at least this many items, to avoid
# the overhead of multiple processes for small books.
MIN_ITEMS_PER_CHUNK = 500

# WeasyPrint bookmark coordinates are in CSS pixels, PDF coordinates are in points.
PX_TO_PT = 0.75


def cover_html():
    return (
        "<h1 class=title-main>tldr pages book</h1>"
        + "<div class=title-sub>Simplified and community-driven man pages</div>"
        + "<div class=title-sub><em><small>Generated on "
        + datetime.now().strftime("%c")
        + "</small></em></div><br><br>"
        + "<div class=title-sub>Website: <a href=https://tldr.sh>https://tldr.sh</a></div><br>"
        + "<div class=title-sub>GitHub: <a href=https://github.com/tldr-pages/tldr>https://github.com/tldr-pages/tldr</a></div><br>"
        + PAGE_BREAK
    )


def collect_items(loc, platform):
    """Return the book as an ordered list of items: a title page for every directory
    ("dir", name) followed by all of its pages ("page", name, path, number)."""
    items = []
    for operating_sys in sorted(os.listdir(loc)):
        if platform and operating_sys not in platform:
            continue
        items.append(("dir", operating_sys))
        for page_number, md in enumerate(
            sorted(glob.glob(os.path.join(loc, operating_sys, "*.md"))), start=1
        ):
            items.append(("page", operating_sys, md, page_number))
    return items


def split_items(items, chunk_count):
    """Split the items in `chunk_count` consecutive chunks of (nearly) equal size."""
    size = math.ceil(len(items) / chunk_count)
    return [items[i : i + size] for i in range(0, len(items), size)]


def render_chunk(items, cover, csslist):
    """Render the items to a PDF. Returns the PDF, its bookmark tree and the number of
    top-level bookmarks that continue a directory started in a previous chunk."""
    # Reuse a single Markdown instance: markdown.markdown() builds a new one on every call, which is
    # slow when converting line by line. reset() restores it to a clean state between lines.
    md_converter = markdown.Markdown()

    html = ['<!doctype html><html><head><meta charset="utf-8"></head><body>']
    if cover:
        html.append(cover)

    # Pages that are listed before the first directory title belong to a directory that started
    # in the previous chunk, so their bookmarks have no parent in this chunk.
    continued = 0
    seen_dir = False

    for item in items:
        if item[0] == "dir":
            seen_dir = True
            # Required string to create directory title pages
            html.append("<h1 class=title-dir>" + item[1].capitalize() + "</h1>" + PAGE_BREAK)
            continue

        _, operating_sys, md, page_number = item
        if not seen_dir:
            continued += 1

        # Conversion of Markdown to HTML string
        with open(md, "r") as inp:
            text = inp.readlines()
            # modify our page to have an H2 header, so that it is grouped under
            # the H1 header for the directory
            text[0] = "<h2 class='title-page'>" + text[0][2:] + "</h2>"
            for line in text:
                if line.startswith(">"):
                    line = "####" + line[1:]
                md_converter.reset()
                html.append(md_converter.convert(line))
        html.append(PAGE_BREAK)
        print(f"Rendered page {page_number} of the directory {operating_sys}", flush=True)

    html.append("</body></html>")

    document = HTML(string="".join(html)).render(
        stylesheets=[CSS(filename=css) for css in csslist]
    )
    return document.write_pdf(), document.make_bookmark_tree(), continued


def add_bookmarks(writer, nodes, parent, page_offset, page_heights):
    """Recursively add WeasyPrint bookmark nodes to the outline of the merged PDF.
    Returns the number of bookmarks added."""
    count = 0
    for label, (page, x, y), children, _state in nodes:
        top = page_heights[page] - y * PX_TO_PT
        item = writer.add_outline_item(
            label, page_offset + page, parent=parent, fit=Fit.xyz(x * PX_TO_PT, top, None)
        )
        count += 1 + add_bookmarks(writer, children, item, page_offset, page_heights)
    return count


def count_bookmarks(nodes):
    return sum(1 + count_bookmarks(children) for _, _, children, _ in nodes)


def merge_chunks(results):
    """Merge the rendered chunks into one PDF and rebuild the bookmark hierarchy."""
    writer = PdfWriter()
    expected_bookmarks = 0
    added_bookmarks = 0
    directory_item = None  # outline item of the directory that is currently being processed

    for pdf, tree, continued in results:
        reader = PdfReader(BytesIO(pdf))
        page_offset = len(writer.pages)
        writer.append(reader, import_outline=False)
        page_heights = [float(page.mediabox.height) for page in reader.pages]

        expected_bookmarks += count_bookmarks(tree)

        # Bookmarks of pages in a directory that started in a previous chunk
        added_bookmarks += add_bookmarks(
            writer, tree[:continued], directory_item, page_offset, page_heights
        )
        # Every remaining top-level bookmark is the title of a directory (or the book).
        for node in tree[continued:]:
            directory_item = writer.add_outline_item(
                node[0],
                page_offset + node[1][0],
                fit=Fit.xyz(node[1][1] * PX_TO_PT, page_heights[node[1][0]] - node[1][2] * PX_TO_PT, None),
            )
            added_bookmarks += 1 + add_bookmarks(
                writer, node[2], directory_item, page_offset, page_heights
            )

    if added_bookmarks != expected_bookmarks:
        raise RuntimeError(
            f"Merging lost bookmarks: expected {expected_bookmarks}, got {added_bookmarks}"
        )

    output = BytesIO()
    writer.write(output)
    return output.getvalue(), len(writer.pages)


def main(loc, colorscheme, output_filename, platform, jobs):
    # Checking correctness of path
    if not os.path.isdir(loc):
        print("Invalid directory. Please try again!", file=sys.stderr)
        sys.exit(1)

    # Set up css style sheets
    csslist = ["basic.css"]
    if colorscheme != "basic":
        csslist.append(f"{colorscheme}.css")

    items = collect_items(loc, platform)
    cover = cover_html()

    chunk_count = max(1, min(jobs, len(items) // MIN_ITEMS_PER_CHUNK))
    chunks = split_items(items, chunk_count)

    # Writing the PDF to disk
    if platform:
        output_filename = f"{output_filename[:-4]}-{'+'.join(platform)}.pdf"

    print(f"\nConverting all pages to PDF using {len(chunks)} process(es)...", flush=True)
    if len(chunks) == 1:
        pdf, _, _ = render_chunk(chunks[0], cover, csslist)
    else:
        with ProcessPoolExecutor(max_workers=len(chunks)) as executor:
            futures = [
                executor.submit(render_chunk, chunk, cover if index == 0 else None, csslist)
                for index, chunk in enumerate(chunks)
            ]
            # result() re-raises any exception of a worker, which aborts the build.
            results = [future.result() for future in futures]
        print("\nMerging the PDFs...", flush=True)
        pdf, page_count = merge_chunks(results)
        if page_count != sum(len(PdfReader(BytesIO(r[0])).pages) for r in results):
            raise RuntimeError("Merging lost pages")

    with open(output_filename, "wb") as out:
        out.write(pdf)

    if os.path.exists(output_filename):
        print(f"\nCreated {output_filename} in the current directory!\n")


if __name__ == "__main__":
    # Parsing the arguments
    parser = argparse.ArgumentParser(
        prog="tldr-pages-to-pdf",
        description="A Python script to generate a single PDF document with all the `tldr` pages.",
    )
    parser.add_argument("dir_path", help="Path to the 'pages' directory")
    parser.add_argument(
        "-c",
        "--color",
        choices=["solarized-light", "solarized-dark", "basic"],
        default="basic",
        help="Color scheme of the PDF",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="tldr-book.pdf",
        help="Custom filename for the output PDF (default is 'tldr-book.pdf')",
    )
    parser.add_argument(
        "-p",
        "--platform",
        nargs="+",
        help="Specify one or more platforms to generate PDFs for",
    )
    parser.add_argument(
        "-j",
        "--jobs",
        type=int,
        default=os.cpu_count() or 1,
        help="Number of processes used to render large books (default is the number of CPU cores)",
    )
    args = parser.parse_args()

    main(args.dir_path, args.color, args.output, args.platform, max(1, args.jobs))
