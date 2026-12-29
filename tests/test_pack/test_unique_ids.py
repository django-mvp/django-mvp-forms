"""The ids and radio groups the layout objects draw, with forms side by side."""

import re
from collections import Counter

import pytest
from django.forms import formset_factory

from mvp_forms.layout import (
    Accordion,
    AccordionGroup,
    Fieldset,
    Modal,
    Tab,
    TabHolder,
)
from tests.forms import StructureForm, formset_helper

REFERENCES = ["aria-describedby", "aria-labelledby", "for"]
FormSet = formset_factory(StructureForm, extra=2)


def every_container():
    """One of each layout object that invents an id, holding a field of its own."""
    return (
        TabHolder(Tab("One", "first"), Tab("Two", "second")),
        Accordion(AccordionGroup("Main", "third")),
        Fieldset("Address", collapsible=True),
        Fieldset("Address", collapsible=True),
        Fieldset("住所", "fourth", collapsible=True),
        Modal(title="Details"),
        Modal(title="More"),
    )


def references_in(soup):
    found = []
    for tag in soup.find_all(attrs=lambda attrs: attrs):
        for name in REFERENCES:
            if tag.has_attr(name):
                found += [(tag, name, token) for token in tag[name].split()]
    return found


def assert_each_id_is_drawn_once_and_each_reference_resolves(soup):
    ids = Counter(tag["id"] for tag in soup.find_all(id=True))
    assert [name for name, count in ids.items() if count > 1] == []
    unresolved = [
        f"{name}={token}" for _, name, token in references_in(soup) if token not in ids
    ]
    assert unresolved == []
    groups = {radio["name"] for radio in soup.find_all("input", class_="tab")}
    assert len(groups) == len(soup.find_all("div", class_="tabs"))


@pytest.mark.parametrize("bound", [False, True], ids=["unbound", "in error"])
class TestLayoutObjectsOnOnePage:
    def test_one_form_draws_no_id_twice(self, draw, bound):
        form = StructureForm({} if bound else None, layout=every_container())

        soup = draw("{% crispy form %}", form=form)

        assert_each_id_is_drawn_once_and_each_reference_resolves(soup)

    def test_two_prefixed_forms_draw_no_id_twice(self, draw, bound):
        data = {} if bound else None
        first = StructureForm(data, prefix="a", layout=every_container())
        second = StructureForm(data, prefix="b", layout=every_container())

        soup = draw("{% crispy first %}{% crispy second %}", first=first, second=second)

        assert_each_id_is_drawn_once_and_each_reference_resolves(soup)
        for prefix in ("a", "b"):
            ids = [tag["id"] for tag in soup.find_all(id=True)]
            assert any(re.match(rf"{prefix}-", found) for found in ids)

    def test_the_forms_of_a_formset_draw_no_id_twice(self, draw, bound):
        data = {"form-TOTAL_FORMS": "2", "form-INITIAL_FORMS": "0"}
        formset = FormSet(data if bound else None)
        helper = formset_helper(*every_container())

        soup = draw("{% crispy formset helper %}", formset=formset, helper=helper)

        assert len(soup.find_all("div", class_="tabs")) == 2
        assert_each_id_is_drawn_once_and_each_reference_resolves(soup)


class TestAnIdTheDeveloperWrote:
    def test_it_is_left_as_written_in_a_prefixed_form(self, draw):
        layout = (
            TabHolder(Tab("One", "first", css_id="mine")),
            Fieldset("Own", "second", css_id="own"),
        )
        form = StructureForm(None, prefix="a", layout=layout)

        soup = draw("{% crispy form %}", form=form)

        assert soup.find(id="mine")
        assert soup.find(id="own")


class TestAModal:
    def test_it_carries_neither_a_role_nor_a_tabindex(self, draw):
        form = StructureForm(None, layout=(Modal("first", title="Details"),))

        dialog = draw("{% crispy form %}", form=form).find("dialog")

        assert not dialog.has_attr("role")
        assert not dialog.has_attr("tabindex")
        assert dialog["aria-labelledby"] == "modal_title_id-label"

    def test_it_names_its_title_by_the_prefixed_id(self, draw):
        form = StructureForm(None, prefix="a", layout=(Modal("first", title="Hi"),))

        soup = draw("{% crispy form %}", form=form)

        label = soup.find("dialog")["aria-labelledby"]
        assert soup.find(id=label)
