# Site source

The pages are generated. To rebuild after editing:

    cat build_base.py build_pages.py > build.py && python3 build.py

Run it in a folder next to `site.css`, `site.js`, `img/`, `media/` and `fonts/`, then copy the generated `.html` files to the site root.
`grade.py`, `grade_strong.py` and `nightgrade.py` are the photo color grades used on the real job photos.
