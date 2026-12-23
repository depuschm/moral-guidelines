"""What this website adds to the shared build_site.py (https://github.com/depuschm/guidelines-tooling): its icons
and the section on traditions.

build_site.py passes itself to the functions as `site`, so that they can use its functions."""

from pathlib import Path

SPECIFIC_LABEL = "Domains"
# Sidebar icons from the Lucide set bundled with Zensical, for the general topics and the domains.
# Pages without an entry get the default icon of their kind, so the sidebar stays even.
NAV_ICONS = {
    "general/moral-theories.md": "lucide/book-open",
    "general/reasoning.md": "lucide/lightbulb",
    "general/honesty.md": "lucide/badge-check",
    "general/harm-and-care.md": "lucide/heart-handshake",
    "general/respect-and-consent.md": "lucide/hand",
    "general/fairness.md": "lucide/scale",
    "general/human-rights.md": "lucide/scroll-text",
    "general/responsibility.md": "lucide/user-check",
    "general/character.md": "lucide/sprout",
    "general/relationships.md": "lucide/handshake",
    "general/environment.md": "lucide/leaf",
    "general/animals.md": "lucide/paw-print",
    "general/reading-list.md": "lucide/library",
    "software": "lucide/code",
    "ai": "lucide/bot",
    "data": "lucide/database",
    "design": "lucide/pen-tool",
    "games": "lucide/gamepad-2",
    "security": "lucide/shield",
    "business": "lucide/briefcase",
    "marketing": "lucide/megaphone",
    "workplace": "lucide/users",
    "research": "lucide/flask-conical",
    "healthcare": "lucide/stethoscope",
    "journalism": "lucide/newspaper",
    "public-service": "lucide/landmark",
    "online": "lucide/message-circle",
}
# One neutral icon for every tradition, rather than religious symbols.
TRADITION_ICON = "lucide/book-marked"
# The cards at the top of the site's home page: General, each group of specific/README.md, the
# checklists and the skills. An area that isn't listed here gets DEFAULT_AREA_ICON.
AREA_ICONS = {
    "General": "lucide/compass",
    "Technology": "lucide/cpu",
    "Business and work": "lucide/briefcase",
    "Science and health": "lucide/stethoscope",
    "Media and public life": "lucide/newspaper",
    "Religious and philosophical traditions": "lucide/book-marked",
    "Checklists": "lucide/list-checks",
    "AI skills": "lucide/sparkles",
}


def cards(site):
    """The cards of the home page between General and Checklists: (title, link, body)."""
    traditions = site.card_links(site.list_under("traditions/README.md", "Traditions"), "traditions/")
    return site.specific_cards() + [("Religious and philosophical traditions", "traditions/README.md", traditions)]


def page_icon(staged):
    """The sidebar icon of a page outside general/ and specific/, or None."""
    if len(staged.parts) == 2 and staged.parts[0] == "traditions" and staged.name != "README.md":
        return TRADITION_ICON
    return None


def navigation(site):
    """The sections of the navigation between General and Checklists."""
    return [site.specific_navigation(), site.nav_entry("Traditions", site.section(Path("traditions/README.md")))]
