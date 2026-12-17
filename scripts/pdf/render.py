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

from pikepdf import ObjectStreamMode, OutlineItem, PageLocation, Pdf
from weasyprint import CSS, HTML
from weasyprint.text.fonts import FontConfiguration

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
    if not items:
        return [items]
    size = math.ceil(len(items) / chunk_count)
    return [items[i : i + size] for i in range(0, len(items), size)]


def render_chunk(items, cover, csslist, first=True, last=True):
    """Render the items to a PDF. Returns the PDF, its bookmark tree and the number of
    top-level bookmarks that continue a directory started in a previous chunk.

    Every page is followed by a page break. To get the same layout as a single process, the break
    between two chunks is moved from the end of a chunk to the start of the next one: otherwise the
    end of a chunk would get an extra empty page."""
    # Reuse a single Markdown instance: markdown.markdown() builds a new one on every call, which is
    # slow when converting line by line. reset() restores it to a clean state between lines.
    md_converter = markdown.Markdown()

    html = ['<!doctype html><html><head><meta charset="utf-8"></head><body>']
    if cover:
        html.append(cover)
    elif not first:
        html.append(PAGE_BREAK)

    # Pages that are listed before the first directory title belong to a directory that started
    # in the previous chunk, so their bookmarks have no parent in this chunk.
    continued = 0
    seen_dir = False

    for item in items:
        if item[0] == "dir":
            seen_dir = True
            # Required string to create directory title pages
            html.append("<h1 class=title-dir>" + item[1].capitalize() + "</h1>")
            html.append(PAGE_BREAK)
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
        print(
            f"Rendered page {page_number} of the directory {operating_sys}", flush=True
        )

    if not last:
        assert html[-1] == PAGE_BREAK
        html.pop()
    html.append("</body></html>")

    # The same font configuration has to be used for the stylesheets and the rendering,
    # otherwise the fonts that are loaded with @font-face are not available.
    font_config = FontConfiguration()
    document = HTML(string="".join(html)).render(
        stylesheets=[CSS(filename=css, font_config=font_config) for css in csslist],
        font_config=font_config,
    )
    return document.write_pdf(), document.make_bookmark_tree(), continued


def build_outline(nodes, page_heights, page_offset):
    """Convert WeasyPrint bookmark nodes to pikepdf outline items.
    Returns a list of items; the page positions are made absolute with `page_offset`."""
    items = []
    for label, (page, x, y), children, _state in nodes:
        item = OutlineItem(
            label,
            page_offset + page,
            PageLocation.XYZ,
            left=x * PX_TO_PT,
            top=page_heights[page] - y * PX_TO_PT,
        )
        item.children.extend(build_outline(children, page_heights, page_offset))
        items.append(item)
    return items


def count_bookmarks(nodes):
    return sum(1 + count_bookmarks(children) for _, _, children, _ in nodes)


def count_outline(items):
    return sum(1 + count_outline(item.children) for item in items)


def merge_chunks(results):
    """Merge the rendered chunks into one PDF and rebuild the bookmark hierarchy."""
    merged = Pdf.new()
    sources = []  # the source PDFs have to stay open until the merged PDF is saved
    root = []  # top-level items of the outline
    # outline item of the directory that is currently being processed
    directory_item = None
    expected_bookmarks = 0

    for pdf, tree, continued in results:
        source = Pdf.open(BytesIO(pdf))
        sources.append(source)
        page_offset = len(merged.pages)
        merged.pages.extend(source.pages)
        page_heights = [
            float(page.mediabox[3]) - float(page.mediabox[1]) for page in source.pages
        ]

        expected_bookmarks += count_bookmarks(tree)

        # Bookmarks of pages in a directory that started in a previous chunk
        continuation = build_outline(tree[:continued], page_heights, page_offset)
        if continuation:
            # A chunk can only continue a directory if a previous chunk started it.
            assert directory_item is not None
            directory_item.children.extend(continuation)

        # Every remaining top-level bookmark is the title of a directory (or the book).
        for item in build_outline(tree[continued:], page_heights, page_offset):
            root.append(item)
            directory_item = item

    total = count_outline(root)
    if total != expected_bookmarks:
        raise RuntimeError(
            f"Merging lost bookmarks: expected {expected_bookmarks}, got {total}"
        )

    with merged.open_outline() as outline:
        outline.root.extend(root)

    output = BytesIO()
    merged.save(output, object_stream_mode=ObjectStreamMode.generate)
    return output.getvalue(), len(merged.pages)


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

    print(
        f"\nConverting all pages to PDF using {len(chunks)} process(es)...", flush=True
    )
    if len(chunks) == 1:
        pdf, _, _ = render_chunk(chunks[0], cover, csslist)
    else:
        with ProcessPoolExecutor(max_workers=len(chunks)) as executor:
            futures = [
                executor.submit(
                    render_chunk,
                    chunk,
                    cover if index == 0 else None,
                    csslist,
                    index == 0,
                    index == len(chunks) - 1,
                )
                for index, chunk in enumerate(chunks)
            ]
            # result() re-raises any exception of a worker, which aborts the build.
            results = [future.result() for future in futures]
        print("\nMerging the PDFs...", flush=True)
        pdf, page_count = merge_chunks(results)
        expected_pages = sum(len(Pdf.open(BytesIO(r[0])).pages) for r in results)
        if page_count != expected_pages:
            raise RuntimeError(
                f"Merging lost pages: expected {expected_pages}, got {page_count}"
            )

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
