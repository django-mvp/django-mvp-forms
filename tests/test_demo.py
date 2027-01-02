"""The demo project's pages and live examples, asserted as rendered."""

# Everything in the demo fails quietly: a page missing from the contents is
# dropped from the sidebar, and a live example whose address does not resolve
# draws an empty frame. So the tests read the built pages and the answers.

import re
import subprocess
import sys
from io import StringIO
from pathlib import Path

import pytest
from bs4 import BeautifulSoup
from controlled_vocabularies.models import ConceptScheme, Record
from django.conf import settings
from django.contrib.messages import get_messages
from django.contrib.sites.models import Site
from django.core.management import call_command
from django.core.management.base import CommandError
from django.shortcuts import resolve_url
from django.test import Client

from demo.examples.third_party.vocabularies import FILES
from demo.examples.urls import urlpatterns as example_urlpatterns
from demo.mounted import docs

SOURCE_DIR = Path(docs.source_dir)
PAGES = sorted(
    path.relative_to(SOURCE_DIR)
    for path in SOURCE_DIR.rglob("*.md")
    if "_build" not in path.parts
)
EXAMPLES = sorted(f"/examples/{pattern.pattern}" for pattern in example_urlpatterns)
SIGN_IN_URL = resolve_url(settings.LOGIN_URL)


def address_of(page):
    """Return the address a Markdown page under the source directory is served at."""
    parts = page.with_suffix("").parts
    if parts[-1] == "index":
        parts = parts[:-1]
    return "/" + "".join(f"{part}/" for part in parts)


@pytest.fixture(scope="session")
def build(tmp_path_factory):
    """Build the pages once, serve them from the build, and return its warnings."""
    build_dir = tmp_path_factory.mktemp("docs")
    finished = subprocess.run(  # noqa: S603
        [sys.executable, "-m", "sphinx", "-q", "-b", "json", SOURCE_DIR, build_dir],
        capture_output=True,
        text=True,
        check=False,
    )
    served = docs.build_dir
    docs.build_dir = build_dir
    yield finished
    docs.build_dir = served


@pytest.fixture(scope="session")
def rendered(build, django_db_setup, django_db_blocker):
    """Return each page's status and parsed HTML, read once for the session."""
    client = Client()
    with django_db_blocker.unblock():
        answers = {page: client.get(address_of(page)) for page in PAGES}
    return {
        page: (answer.status_code, BeautifulSoup(answer.content, "html.parser"))
        for page, answer in answers.items()
    }


def frames(rendered):
    """Return the address of every live example the pages show."""
    return {
        frame["src"]
        for _, soup in rendered.values()
        for frame in soup.select("iframe.mvp-sphinx-example-frame")
    }


class TestSignIn:
    def test_the_sign_in_page_renders(self, client, db) -> None:
        assert client.get(SIGN_IN_URL).status_code == 200

    def test_a_seeded_account_can_sign_in(self, client, django_user_model) -> None:
        django_user_model.objects.create_user(
            username="regular.user@example.com", password="password"
        )
        response = client.post(
            SIGN_IN_URL,
            {"username": "regular.user@example.com", "password": "password"},
        )
        assert response.status_code == 302
        assert "_auth_user_id" in client.session


class TestSeedDemo:
    ACCOUNTS = [
        ("regular.user@example.com", False, False),
        ("staff.user@example.com", True, False),
        ("super.user@example.com", True, True),
    ]

    def test_it_refuses_to_run_with_debug_off(self, db, settings, django_user_model):
        settings.DEBUG = False

        with pytest.raises(CommandError):
            call_command("seed_demo", stdout=StringIO())

        assert not django_user_model.objects.exists()
        assert not ConceptScheme.objects.exists()

    def test_it_creates_the_three_accounts_with_the_known_password(
        self, db, settings, django_user_model
    ) -> None:
        settings.DEBUG = True

        call_command("seed_demo", stdout=StringIO())

        for email, is_staff, is_superuser in self.ACCOUNTS:
            user = django_user_model.objects.get(username=email)
            assert user.check_password("password")
            assert (user.is_staff, user.is_superuser) == (is_staff, is_superuser)

    def test_it_loads_the_example_vocabularies(self, db, settings) -> None:
        settings.DEBUG = True

        call_command("seed_demo", stdout=StringIO())

        assert ConceptScheme.objects.count() == len(FILES)

    def test_running_it_again_changes_nothing(
        self, db, settings, django_user_model
    ) -> None:
        settings.DEBUG = True
        call_command("seed_demo", stdout=StringIO())
        before = (
            django_user_model.objects.count(),
            ConceptScheme.objects.count(),
            Record.objects.count(),
        )

        call_command("seed_demo", stdout=StringIO())

        assert (
            django_user_model.objects.count(),
            ConceptScheme.objects.count(),
            Record.objects.count(),
        ) == before


class TestAcceptedPost:
    def test_a_valid_post_says_it_was_accepted_and_returns_to_the_same_address(
        self, client, db
    ) -> None:
        address = "/examples/checkbox-toggle-switch/"

        response = client.post(address, {})

        assert response.status_code == 302
        assert response.url == address
        shown = [message.level_tag for message in get_messages(response.wsgi_request)]
        assert shown == ["success"]


class TestSiteName:
    def test_the_site_is_named_after_the_demo_once_migrations_have_run(
        self, db
    ) -> None:
        assert Site.objects.get(pk=settings.SITE_ID).name == "MVP Forms"


class TestPages:
    def test_they_build_with_no_warning(self, build) -> None:
        assert build.returncode == 0
        assert build.stderr == ""

    @pytest.mark.parametrize("page", PAGES, ids=str)
    def test_each_is_served(self, rendered, page) -> None:
        assert rendered[page][0] == 200

    @pytest.mark.parametrize("page", PAGES, ids=str)
    def test_the_sidebar_links_each(self, rendered, page) -> None:
        _, soup = rendered[page]
        sidebar = soup.find("nav", attrs={"aria-label": "MVP Forms"})

        assert sidebar.find("a", href=address_of(page))


class TestLiveExamples:
    def test_every_example_is_shown_on_a_page(self, rendered) -> None:
        assert frames(rendered) == set(EXAMPLES)

    @pytest.mark.parametrize("address", EXAMPLES)
    def test_each_draws_a_form(self, client, db, address) -> None:
        response = client.get(address)

        assert response.status_code == 200
        assert BeautifulSoup(response.content, "html.parser").find("form")

    @pytest.mark.parametrize("address", EXAMPLES)
    def test_each_answers_a_post_of_nothing(self, client, db, address) -> None:
        assert client.post(address, {}).status_code in {200, 302}


@pytest.mark.e2e
class TestLiveExamplesInABrowser:
    PAGE = "/third-party-support/django-countries/"
    COUNTRIES = ["/examples/countries/", "/examples/countries/first/"]
    COUNTRIES.append("/examples/countries/fetched/")

    def test_the_countries_examples_start_clean_fit_their_height_and_follow_the_theme(
        self, build, page, live_server
    ) -> None:
        errors = []
        page.route(re.compile(r"^https://"), lambda route: route.abort())
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(f"{live_server.url}{self.PAGE}", wait_until="domcontentloaded")
        frames = page.locator("iframe.mvp-sphinx-example-frame")
        assert frames.count() == len(self.COUNTRIES)

        inside = []
        for index in range(frames.count()):
            frames.nth(index).scroll_into_view_if_needed()
            frame = frames.nth(index).element_handle().content_frame()
            frame.wait_for_load_state("load")
            frame.wait_for_function(
                "[...document.querySelectorAll('select[data-tom-select]')]"
                ".every((select) => select.tomselect)"
            )
            inside.append(frame)
        page.evaluate("localStorage.setItem('theme', 'dim')")

        for frame in inside:
            frame.wait_for_function(
                "window.frameElement.getBoundingClientRect().height"
                " === document.documentElement.scrollHeight"
            )
            frame.wait_for_function(
                "document.documentElement.getAttribute('data-theme') === 'dim'"
            )
        assert errors == []


def soup_of(client, address, data=None):
    """Return the parsed answer to a GET, or to a POST of ``data``."""
    answer = client.get(address) if data is None else client.post(address, data)
    return BeautifulSoup(answer.content, "html.parser")


class TestStandardFieldsExample:
    def test_the_sent_example_shows_a_form_wide_error_ahead_of_a_field_error(
        self, client, db
    ) -> None:
        soup = soup_of(client, "/examples/standard-fields-sent/")

        alerts = soup.find_all(attrs={"role": "alert"})
        assert len(alerts) == 1
        alert = alerts[0]
        assert alert.find("p")
        assert soup.find(id="id_text")["aria-invalid"] == "true"
        first_field = soup.find(id="div_id_text")
        assert alert.find_all_next(id="div_id_text") == [first_field]

    def test_the_form_stays_a_plain_django_form(self) -> None:
        from demo.examples.standard_fields import StandardFieldsForm

        form = StandardFieldsForm()
        assert not hasattr(form, "helper")


class TestLayoutObjectsExamples:
    def test_a_multi_field_groups_its_fields_each_with_its_own_error(
        self, client, db
    ) -> None:
        soup = soup_of(client, "/examples/multi-field/", {})

        group = soup.find(id="id_street").find_parent("fieldset")
        assert group.find("legend")
        for name in ("street", "town", "postcode"):
            assert group.find(id=f"id_{name}_error") is not None

    def test_the_form_carries_a_hidden_input(self, client, db) -> None:
        soup = soup_of(client, "/examples/multi-field/")

        hidden = soup.find("input", attrs={"name": "step"})
        assert hidden["type"] == "hidden"
        assert hidden["value"] == "delivery"


class TestFormsetExamples:
    @pytest.mark.parametrize("name", ["stacked", "table"])
    def test_ordering_is_on_as_well_as_deletion(self, client, db, name) -> None:
        soup = soup_of(client, f"/examples/formset-{name}/")

        assert soup.find("input", attrs={"name": "form-0-ORDER"})
        assert soup.find("input", attrs={"name": "form-0-DELETE"})

    @pytest.mark.parametrize("name", ["stacked", "table"])
    def test_the_sent_order_shows_every_kind_of_error(self, client, db, name) -> None:
        soup = soup_of(client, f"/examples/formset-{name}-errors/")

        # One alert for the formset, one for the line that fails as a whole.
        formset_wide, line_wide = soup.find_all(attrs={"role": "alert"})
        assert soup.find(attrs={"name": "form-1-quantity", "aria-invalid": "true"})
        assert line_wide.find_parent(["td", "fieldset"]) is not None
        assert formset_wide.find_parent(["td", "fieldset"]) is None


ROWS_EXAMPLES = [
    "/examples/pattern-mask-rows/",
    "/examples/partial-date-rows/",
    "/examples/coordinate-rows/",
    "/examples/tom-select-rows/",
]
MODAL_EXAMPLES = [
    "/examples/pattern-mask-modal/",
    "/examples/partial-date-modal/",
    "/examples/coordinate-modal/",
    "/examples/tom-select-modal/",
]


class TestWidgetsInFormsetsAndModals:
    @pytest.mark.parametrize("address", ROWS_EXAMPLES)
    def test_a_row_can_be_added_from_the_empty_form(self, client, db, address) -> None:
        soup = soup_of(client, address)

        template = soup.find("template", id="empty-row")
        assert "__prefix__" in template.decode_contents()
        assert soup.find("button", id="add-row")

    @pytest.mark.parametrize("address", MODAL_EXAMPLES)
    def test_the_widget_sits_in_a_modal_that_opens_for_an_error(
        self, client, db, address
    ) -> None:
        closed = soup_of(client, address).find("dialog")
        opened = soup_of(client, address, {"name": "x"}).find("dialog")

        assert not closed.has_attr("open")
        assert opened.has_attr("open")
        assert opened.find(attrs={"aria-invalid": "true"})

    def test_the_partial_dates_start_with_their_values(self, client, db) -> None:
        soup = soup_of(client, "/examples/partial-date-rows/")

        first = soup.find_all(attrs={"name": re.compile(r"^form-0-visited")})
        assert [tag.get("value") for tag in first if tag.get("value")] == ["2019"]

    def test_a_control_of_this_package_sits_beside_django_tomselect_and_a_select(
        self, client, db
    ) -> None:
        soup = soup_of(client, "/examples/tom-select-beside/")

        assert soup.find("select", attrs={"name": "topic", "data-tom-select": True})
        assert soup.find("select", attrs={"name": "country"})
        assert soup.find("select", attrs={"name": "stock"})
        assert soup.find("script", src=re.compile("mvp_forms/tomselect.js"))


class TestDjangoTomselectExamples:
    def test_a_sent_form_shows_what_it_cleaned_to(self, client, db) -> None:
        soup = soup_of(
            client,
            "/examples/django-tomselect/beside/",
            {"country": "Kenya", "continent": "africa", "city": "Nairobi"},
        )

        status = soup.find(id="cleaned")
        assert "Nairobi" in status.get_text()
        assert "africa" in status.get_text()

    def test_every_size_colour_the_variant_and_the_states_are_drawn(
        self, client, db
    ) -> None:
        from demo.examples.third_party.tomselect import COLOURS, SIZES

        soup = soup_of(client, "/examples/django-tomselect/modifiers/")
        classes = {
            name for tag in soup.find_all("select") for name in tag.get("class", [])
        }

        assert {f"select-{size}" for size in SIZES} - {"select-md"} <= classes
        assert {f"select-{colour}" for colour in COLOURS} <= classes
        assert "select-ghost" in classes
        assert soup.find("select", attrs={"name": "disabled"}).has_attr("disabled")
        assert soup.find("select", attrs={"name": "in_error"})["aria-invalid"] == "true"

    def test_a_control_sits_in_a_modal_and_in_a_table(self, client, db) -> None:
        modal = soup_of(client, "/examples/django-tomselect/modal/")
        table = soup_of(client, "/examples/django-tomselect/table/")

        assert modal.find("dialog").find("select", attrs={"name": "country"})
        assert table.find("td").find_parent("table")
        assert table.find("select", attrs={"name": "form-0-country"}).find_parent("td")

    def test_the_fetched_form_is_drawn_only_when_fetched(self, client, db) -> None:
        page = soup_of(client, "/examples/django-tomselect/fetched/")
        fetched = soup_of(client, "/examples/django-tomselect/fetched/?fetch=1")

        assert page.find("form", attrs={"hx-get": True})
        assert page.find("select") is None
        assert fetched.find(id="fetched-form").find("select", attrs={"name": "country"})


def classes_on(soup, *tags):
    """Return every class on the elements of the given tag names."""
    return {name for tag in soup.find_all(tags) for name in tag.get("class", [])}


class TestEveryChoiceExamples:
    def test_every_size_colour_and_variant_is_on_an_input_and_a_button(
        self, client, db
    ) -> None:
        from mvp_forms.modifiers import Modifiers

        drawn = set()
        for address in ("every-size", "every-colour", "every-variant"):
            drawn |= classes_on(
                soup_of(client, f"/examples/{address}/"), "input", "button"
            )

        for kind in ("size", "color", "variant"):
            for component in ("input", "btn"):
                table = Modifiers.tables[kind][component]
                assert set(table.values()) <= drawn, (kind, component)

    def test_the_size_example_draws_one_field_and_one_button_apart(
        self, client, db
    ) -> None:
        soup = soup_of(client, "/examples/size/")

        assert "textarea-lg" in soup.find("textarea")["class"]
        buttons = {
            tag.get_text(strip=True): tag["class"]
            for tag in soup.find_all(["button", "input"])
            if "btn" in tag.get("class", [])
        }
        assert "btn-lg" in buttons["Preview"]
