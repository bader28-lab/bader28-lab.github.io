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
| `menu.css`, `menu.js` | Navigation bar shared by every project page, including those served from other repositories |
| `CHANGELOG.md` | What changed in each version |
| `img/`, `fonts/` | Project screenshots and web fonts (Archivo and Nunito, SIL Open Font License) |
| `CNAME` | Custom domain |

## Versions

- `main` is the live site: every push to it goes online.
- `draft` is for work in progress. It is merged into `main` once checked.
- Each published version gets a line in [`CHANGELOG.md`](CHANGELOG.md), a tag and a release.

The presentations and notebooks of four projects (undernutrition, wine shop, music streaming, poultry export) are versioned in their own repositories.

## Author

Bader B., Data Analyst. [LinkedIn](https://www.linkedin.com/in/bader-b-2340a13b6/) · [GitHub](https://github.com/bader28-lab)
