# bader.page

Source of my portfolio site: [bader.page](https://bader.page), in French and English.

The site is static, with no cookies and no trackers. All the content lives in `build.py`, which uses only the Python standard library.

```bash
python build.py               # writes the pages, sitemap.xml, robots.txt and llms.txt
python -m http.server 8000    # preview at http://localhost:8000
```

| Path | Content |
|---|---|
| `build.py` | Texts, styles and page generator |
| `projects.py` | Generator of the project pages (slides, reports, SQL queries), needs `mistune` and `pygments` |
| `index.html`, `en/index.html`, project folders | Generated pages |
| `img/`, `fonts/` | Project screenshots and web fonts (Archivo and Nunito, SIL Open Font License) |
| `CNAME` | Custom domain |

## Author

Bader B., Data Analyst. [LinkedIn](https://www.linkedin.com/in/bader-b-2340a13b6/) · [GitHub](https://github.com/bader28-lab)
