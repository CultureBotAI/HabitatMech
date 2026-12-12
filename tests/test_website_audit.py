"""Regressions for the published-site audit #1504–#1511."""
from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from scripts import render_pages as site


def environment():
    env = Environment(loader=FileSystemLoader(site.TEMPLATES_DIR),
                      autoescape=select_autoescape(['html']))
    env.filters['graph_svg'] = lambda value, *_: ''
    return env


def test_mesh_resolver_accepts_canonical_descriptors_and_keeps_unknowns_unlinked():
    assert site.term_iri('mesh:D000038') == 'https://id.nlm.nih.gov/mesh/D000038.html'
    assert site.term_iri('MESH:D013492') == 'https://id.nlm.nih.gov/mesh/D013492.html'
    assert site.term_iri('mesh:invalid') is None
    assert site.term_iri('unknown:123') is None


def test_curation_urls_are_escaped_clickable_and_preserve_punctuation():
    notes = '<script>bad()</script> Read (https://pubmed.ncbi.nlm.nih.gov/10731891/). plain text.'
    html = environment().get_template('habitat.html').render(r={
        'decisions': [{'changes': notes}], 'sources': [], 'label': 'fixture'}, stats={})
    assert 'href="https://pubmed.ncbi.nlm.nih.gov/10731891/"' in html
    assert '&lt;script&gt;bad()&lt;/script&gt;' in html
    assert '</a>). plain text.' in html
    assert 'rel="noopener noreferrer"' in html


def test_reviewed_engineered_pages_have_exact_pubmed_links(repo_root):
    class Links(HTMLParser):
        def __init__(self):
            super().__init__()
            self.hrefs = []

        def handle_starttag(self, tag, attrs):
            if tag == "a":
                self.hrefs.extend(value for name, value in attrs if name == "href")

    for label, identifier, pmid in [
        ("biofilm", "6b1f16702e", "18615526"), ("biofilm", "b77f846671", "20714445"),
        ("biofilm", "5eaebd18a7", "20714445"),
        ("biofilm", "080ba885f8", "16936064"), ("biofilm", "6940086ae0", "25514396"),
        ("biofilm", "6e59960397", "16936064"),
        ("biomass", "262a789a98", "29564535"), ("biomass", "82a6b2e83f", "29564535"),
        ("biomass", "555431c596", "27029554"),
        ("bioreactor", "c4bf3d0c83", "15889396"), ("bioreactor", "15c94449af", "15246435"),
        ("bioreactor", "cb827f4a50", "15246435"), ("bioreactor", "00fe86978b", "15246435"),
    ]:
        page = repo_root / f"pages/habitats/{label}-habitatmech-gold-{identifier}.html"
        parser = Links()
        parser.feed(page.read_text(encoding="utf-8"))
        assert [href for href in parser.hrefs if "pubmed.ncbi.nlm.nih.gov" in href] == [
            f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/",
        ]


def test_term_request_keeps_full_long_and_short_rationales():
    long = 'explanation ' * 35 + 'final words'
    html = environment().get_template('term_requests.html').render(
        requests=[{'label': 'long', 'note': long}, {'label': 'short', 'note': 'Short reason.'}], stats={})
    assert long in html and 'Short reason.' in html
    # Verify the projection feeding this template no longer slices source notes.
    source = Path(site.__file__).read_text()
    assert 'decision.get("notes", "")[:220]' not in source


def test_status_copy_does_not_infer_human_review():
    html = environment().get_template('index.html').render(stats={})
    assert 'REVIEWED status' in html
    assert 'counts do not establish human review' in html
    assert 'have had no human review' not in html


def test_shared_map_keeps_navigation_legacy_download_and_coverage_on_both_pages():
    env = environment()
    context = dict(stats={}, text_map_enabled=True,
                   text_map_summary='The text map covers 3 of 4 habitat records.')
    html = env.get_template('text_map.html').render(root='../', **context)
    landing = env.get_template('index.html').render(root='', **context)
    for expected in ('href="../index.html"', 'href="../browse.html"', 'All Mech projects',
                     'creativecommons.org/licenses/by/4.0/', 'LICENSE-CODE',
                     'href="../text-map-source/index.html"', 'data-claw-map data-index="index.json"',
                     'data-record-root="../"', "import('./viewer.js')", 'href="viewer.css"'):
        assert expected in html
    assert "<iframe" not in html
    assert context['text_map_summary'] in html and context['text_map_summary'] in landing
    assert 'href="text-map-source/points.json"' in landing


def test_custom_404_links_recover_from_nested_missing_paths():
    html = environment().get_template('not_found.html').render(root=site.SITE_BASE, stats={})
    assert f'href="{site.SITE_BASE}browse.html"' in html


def test_unified_facets_search_and_theme_toggle_present():
    env = environment()
    index_html = env.get_template('index.html').render(stats={'total': 3209}, root='')
    assert 'class="hero-search"' in index_html
    assert 'theme-toggle.js' in index_html

    browse_html = env.get_template('browse.html').render(stats={'total': 3209}, categories=[], root='')
    assert 'class="browse-layout"' in browse_html
    assert 'class="facet-sidebar"' in browse_html

    cat_html = env.get_template('category.html').render(
        category='AQUATIC', description='', records=[], total=0,
        page=1, pager=[], index_url='aquatic.json', root='../', stats={}
    )
    assert 'class="browse-layout"' in cat_html
    assert 'class="facet-sidebar"' in cat_html
    assert 'class="page-search"' in cat_html

    map_html = env.get_template('text_map.html').render(root='../', stats={}, text_map_enabled=True)
    assert 'class="browse-layout"' in map_html
    assert 'class="facet-sidebar"' in map_html

