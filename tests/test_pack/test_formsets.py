"""A formset drawn by the pack, stacked and as a table."""

import pytest
from crispy_forms.layout import Submit

from mvp_forms.formsets import StackedForms, TablePanel
from mvp_forms.modifiers import FormChoices
from tests.forms import (
    ChoiceLineFormSet,
    KeptLineFormSet,
    LineForm,
    MarkupLineForm,
    MarkupLineFormSet,
    MarkupRuledLineFormSet,
    MediaFormSet,
    OrderedLineFormSet,
    RuledLineFormSet,
    formset_helper,
    ruled_data,
)

SOURCES = ["{% crispy formset %}", "{{ formset|crispy }}"]
MANAGEMENT = ["TOTAL_FORMS", "INITIAL_FORMS", "MIN_NUM_FORMS", "MAX_NUM_FORMS"]
KINDS = ["plain_formset", "model_formset", "inline_formset"]
TABLE = "daisyui/table_inline_formset.html"
TAG = "{% crispy formset helper %}"


def names_in(tag):
    return {found["name"] for found in tag.find_all(attrs={"name": True})}


def names_of(form):
    return {form.add_prefix(name) for name in form.fields}


def container_of(soup, formset, index):
    others = set().union(
        *(names_of(form) for i, form in enumerate(formset.forms) if i != index)
    )
    own = names_of(formset.forms[index])
    node = soup.find(attrs={"name": min(own)})
    while not names_in(node.parent) & others:
        node = node.parent
    return node


@pytest.mark.django_db
class TestStackedFormset:
    @pytest.mark.parametrize("source", SOURCES)
    def test_each_form_is_drawn_in_order_in_a_container_of_its_own(
        self, draw, plain_formset, source
    ):
        formset = plain_formset()

        soup = draw(source, formset=formset)

        containers = [container_of(soup, formset, i) for i in range(3)]
        assert [names_in(tag) for tag in containers] == [
            names_of(form) for form in formset.forms
        ]
        assert all(tag.name == "fieldset" for tag in containers)
        drawn = [tag["name"] for tag in soup.find_all(attrs={"name": True})]
        assert [n for n in drawn if n.endswith("-name")] == [
            form.add_prefix("name") for form in formset.forms
        ]

    @pytest.mark.parametrize("source", SOURCES)
    def test_the_management_form_is_drawn_once_field_by_field(
        self, draw, plain_formset, source
    ):
        formset = plain_formset()

        soup = draw(source, formset=formset)

        for name in MANAGEMENT:
            inputs = soup.find_all(attrs={"name": formset.add_prefix(name)})
            assert len(inputs) == 1
            assert inputs[0]["type"] == "hidden"

    @pytest.mark.parametrize("source", SOURCES)
    @pytest.mark.parametrize("kind", [*KINDS, "no_forms_formset"])
    def test_a_drawn_formset_binds_to_the_same_number_of_forms_and_is_valid(
        self, draw, posted, request, source, kind
    ):
        build = request.getfixturevalue(kind)
        unbound = build()

        soup = draw(source, formset=unbound)
        bound = build(posted(soup))

        assert bound.is_valid(), bound.errors
        assert len(bound.forms) == len(unbound.forms)

    @pytest.mark.parametrize("source", SOURCES)
    @pytest.mark.parametrize("kind", ["model_formset", "inline_formset"])
    def test_every_hidden_field_is_inside_its_form_s_container(
        self, draw, request, source, kind
    ):
        formset = request.getfixturevalue(kind)()

        soup = draw(source, formset=formset)

        for index, form in enumerate(formset.forms):
            container = container_of(soup, formset, index)
            hidden = {field.html_name for field in form.hidden_fields()}
            assert hidden
            assert hidden <= names_in(container)

    @pytest.mark.parametrize("source", SOURCES)
    def test_a_field_is_the_same_markup_as_in_a_single_form(
        self, draw, plain_formset, source
    ):
        formset = plain_formset()
        form = LineForm(prefix=formset.forms[0].prefix, use_required_attribute=False)

        in_formset = draw(source, formset=formset)
        alone = draw("{{ form|crispy }}", form=form)

        for name in ("name", "quantity"):
            frame = "div_" + form[name].auto_id
            assert in_formset.find(id=frame) is not None
            assert str(in_formset.find(id=frame)) == str(alone.find(id=frame))

    def test_a_formset_with_no_helper_is_drawn_stacked(self, draw, plain_formset):
        formset = plain_formset()

        soup = draw("{% crispy formset %}", formset=formset)

        assert len(soup.find_all("form")) == 1
        assert [container_of(soup, formset, i).name for i in range(3)] == [
            "fieldset"
        ] * 3

    def test_one_form_element_wraps_the_whole_formset(self, draw, plain_formset):
        formset = plain_formset()

        soup = draw(
            "{% crispy formset helper %}", formset=formset, helper=formset_helper()
        )

        wrapper = soup.find_all("form")
        assert len(wrapper) == 1
        assert names_in(wrapper[0]) >= set().union(*map(names_of, formset.forms))
        assert wrapper[0].find(attrs={"name": formset.add_prefix("TOTAL_FORMS")})

    def test_no_form_element_is_drawn_when_the_helper_asks_for_none(
        self, draw, plain_formset
    ):
        formset = plain_formset()

        soup = draw(
            "{% crispy formset helper %}",
            formset=formset,
            helper=formset_helper(form_tag=False),
        )

        assert soup.find("form") is None
        assert soup.find(attrs={"name": formset.forms[0].add_prefix("name")})

    def test_the_filter_draws_no_form_element(self, draw, plain_formset):
        soup = draw("{{ formset|crispy }}", formset=plain_formset())

        assert soup.find("form") is None

    def test_a_helper_layout_is_applied_to_each_form(self, draw, plain_formset):
        formset = plain_formset()

        soup = draw(
            "{% crispy formset helper %}",
            formset=formset,
            helper=formset_helper("name", form_tag=False),
        )

        for index, form in enumerate(formset.forms):
            container = container_of(soup, formset, index)
            assert names_in(container) == {
                form.add_prefix("name"),
                form.add_prefix("ref"),
            }

    def test_a_button_added_to_the_helper_is_drawn_once(self, draw, plain_formset):
        soup = draw(
            "{% crispy formset helper %}",
            formset=plain_formset(),
            helper=formset_helper(buttons=[Submit("save", "Save")]),
        )

        assert len(soup.find_all(attrs={"name": "save"})) == 1

    def test_the_formset_s_media_is_drawn_once(self, draw):
        formset = MediaFormSet()

        soup = draw("{% crispy formset %}", formset=formset)

        scripts = soup.find_all("script", src=lambda src: src.endswith("media.js"))
        assert len(scripts) == 1

    def test_the_media_is_left_out_when_the_helper_asks_for_none(self, draw):
        soup = draw(
            "{% crispy formset helper %}",
            formset=MediaFormSet(),
            helper=formset_helper(include_media=False),
        )

        assert soup.find("script") is None


def inputs_in(tag):
    return [
        found
        for found in tag.find_all(["input", "select", "textarea"])
        if found.get("type") != "hidden"
    ]


def table_helper(*layout, **settings):
    return formset_helper(*layout, template=TABLE, **settings)


@pytest.mark.django_db
class TestTableFormset:
    def test_one_table_has_a_row_per_form_in_order(self, draw, plain_formset):
        formset = plain_formset()

        soup = draw(TAG, formset=formset, helper=table_helper())

        tables = soup.find_all("table")
        assert len(tables) == 1
        assert "table" in tables[0]["class"]
        rows = tables[0].find("tbody").find_all("tr")
        assert [names_in(row) for row in rows] == [
            names_of(form) for form in formset.forms
        ]
        drawn = [found["name"] for found in tables[0].find_all(attrs={"name": True})]
        assert [name for name in drawn if name.endswith("-name")] == [
            form.add_prefix("name") for form in formset.forms
        ]

    def test_there_is_a_heading_per_visible_field_holding_its_label(
        self, draw, plain_formset
    ):
        formset = plain_formset()

        soup = draw(TAG, formset=formset, helper=table_helper())

        headings = soup.find("thead").find_all("th")
        visible = formset.forms[0].visible_fields()
        assert len(headings) == len(visible)
        for heading, field in zip(headings, visible, strict=True):
            assert heading["scope"] == "col"
            assert field.label in heading.get_text()

    def test_a_required_field_s_heading_holds_the_marker_and_an_optional_one_not(
        self, draw, plain_formset
    ):
        formset = plain_formset()

        soup = draw(TAG, formset=formset, helper=table_helper())

        required, optional = soup.find("thead").find_all("th")
        assert required.find(attrs={"aria-hidden": "true"}) is not None
        assert optional.find(attrs={"aria-hidden": "true"}) is None

    def test_every_input_is_named_by_an_aria_label_equal_to_its_label(
        self, draw, plain_formset
    ):
        formset = plain_formset()

        soup = draw(TAG, formset=formset, helper=table_helper())

        for row, form in zip(
            soup.find("tbody").find_all("tr"), formset.forms, strict=True
        ):
            for field in form.visible_fields():
                (found,) = row.find_all(attrs={"name": field.html_name})
                assert found["aria-label"] == field.label
                assert not row.find_all("label")

    def test_an_input_is_described_by_its_help_text_in_the_same_cell(
        self, draw, plain_formset
    ):
        formset = plain_formset()

        soup = draw(TAG, formset=formset, helper=table_helper())

        for row, form in zip(
            soup.find("tbody").find_all("tr"), formset.forms, strict=True
        ):
            helped = row.find(attrs={"name": form.add_prefix("name")})
            unhelped = row.find(attrs={"name": form.add_prefix("quantity")})
            cell = helped.find_parent("td")
            assert cell.find(id=helped["aria-describedby"]) is not None
            assert not unhelped.has_attr("aria-describedby")

    def test_a_group_keeps_its_fieldset_and_the_fieldset_carries_the_label(self, draw):
        formset = ChoiceLineFormSet()

        soup = draw(TAG, formset=formset, helper=table_helper())

        for row, form in zip(
            soup.find("tbody").find_all("tr"), formset.forms, strict=True
        ):
            for field in form.visible_fields():
                fieldset = row.find(id="div_" + field.auto_id)
                assert fieldset.name == "fieldset"
                # A formset's forms write no ``required``, so a required group
                # says so in its name.
                expected = (
                    f"{field.label}, required" if field.field.required else field.label
                )
                assert fieldset["aria-label"] == expected
                assert fieldset.find(attrs={"name": field.html_name}) is not None
                assert not any(
                    option.has_attr("aria-label") for option in inputs_in(fieldset)
                )

    @pytest.mark.parametrize("kind", KINDS)
    def test_every_hidden_field_is_in_its_row_and_adds_no_heading_or_cell(
        self, draw, request, kind
    ):
        formset = request.getfixturevalue(kind)()

        soup = draw(TAG, formset=formset, helper=table_helper())

        visible = formset.forms[0].visible_fields()
        assert len(soup.find("thead").find_all("th")) == len(visible)
        rows = soup.find("tbody").find_all("tr")
        for row, form in zip(rows, formset.forms, strict=True):
            hidden = {field.html_name for field in form.hidden_fields()}
            assert hidden
            assert hidden <= names_in(row.find("td"))
            assert len(row.find_all("td")) == len(visible)
            assert all(
                found.find_parent("td") is not None
                for field in form.hidden_fields()
                for found in row.find_all(attrs={"name": field.html_name})
            )

    @pytest.mark.parametrize("kind", [*KINDS, "no_forms_formset"])
    def test_the_management_form_is_drawn_once(self, draw, request, kind):
        formset = request.getfixturevalue(kind)()

        soup = draw(TAG, formset=formset, helper=table_helper())

        for name in MANAGEMENT:
            inputs = soup.find_all(attrs={"name": formset.add_prefix(name)})
            assert len(inputs) == 1
            assert inputs[0]["type"] == "hidden"

    @pytest.mark.parametrize("kind", [*KINDS, "no_forms_formset"])
    def test_a_drawn_formset_binds_to_the_same_number_of_forms_and_is_valid(
        self, draw, posted, request, kind
    ):
        build = request.getfixturevalue(kind)
        unbound = build()

        soup = draw(TAG, formset=unbound, helper=table_helper())
        bound = build(posted(soup))

        assert bound.is_valid(), bound.errors
        assert len(bound.forms) == len(unbound.forms)

    def test_one_form_element_wraps_the_table(self, draw, plain_formset):
        soup = draw(TAG, formset=plain_formset(), helper=table_helper())

        wrapper = soup.find_all("form")
        assert len(wrapper) == 1
        assert wrapper[0].find("table") is not None

    def test_no_form_element_is_drawn_when_the_helper_asks_for_none(
        self, draw, plain_formset
    ):
        soup = draw(TAG, formset=plain_formset(), helper=table_helper(form_tag=False))

        assert soup.find("form") is None
        assert soup.find("table") is not None

    def test_no_forms_draws_no_table(self, draw, no_forms_formset):
        formset = no_forms_formset()

        soup = draw(TAG, formset=formset, helper=table_helper())

        assert soup.find("table") is None
        assert soup.find(attrs={"name": formset.add_prefix("TOTAL_FORMS")})

    def test_the_template_is_the_only_change_between_the_layouts(
        self, draw, plain_formset
    ):
        formset = plain_formset()

        stacked = draw(TAG, formset=formset, helper=formset_helper(form_tag=False))
        tabled = draw(TAG, formset=formset, helper=table_helper(form_tag=False))

        assert stacked.find("table") is None
        assert tabled.find("table") is not None
        assert names_in(stacked) == names_in(tabled)

    def test_a_helper_layout_is_not_applied(self, draw, plain_formset):
        formset = plain_formset()

        soup = draw(TAG, formset=formset, helper=table_helper("name", form_tag=False))

        rows = soup.find("tbody").find_all("tr")
        assert [names_in(row) for row in rows] == [
            names_of(form) for form in formset.forms
        ]
        assert len(soup.find("thead").find_all("th")) == 2

    def test_the_formset_s_media_is_drawn_once(self, draw):
        soup = draw(TAG, formset=MediaFormSet(), helper=table_helper())

        scripts = soup.find_all("script", src=lambda src: src.endswith("media.js"))
        assert len(scripts) == 1

    def test_a_button_added_to_the_helper_is_drawn_once(self, draw, plain_formset):
        soup = draw(
            TAG,
            formset=plain_formset(),
            helper=table_helper(buttons=[Submit("save", "Save")]),
        )

        assert len(soup.find_all(attrs={"name": "save"})) == 1


REQUIRED = "This field is required."
WHOLE = "The line failed as a whole"
TOO_MUCH = "The lines add up to too much"
REFUSED = "The reference is refused"
LAYOUTS = ["stacked", "table"]
SOUND = [{"name": "a"}, {"name": "b"}, {"name": "c"}]
ALL_THREE = [
    {"name": "a", "quantity": "6"},
    {"name": "", "quantity": "6"},
    {"name": "whole"},
]


def layout_helper(layout, **settings):
    if layout == "table":
        return table_helper(form_tag=False, **settings)
    return formset_helper(form_tag=False, **settings)


def units_of(soup, formset, layout):
    if layout == "table":
        return soup.find("tbody").find_all("tr")
    return [container_of(soup, formset, i) for i in range(len(formset.forms))]


def draw_ruled(draw, layout, lines, formset_class=RuledLineFormSet, **settings):
    formset = formset_class(ruled_data(*lines))
    soup = draw(TAG, formset=formset, helper=layout_helper(layout, **settings))
    return soup, formset, units_of(soup, formset, layout)


def occurrences(soup, message):
    return soup.get_text().count(message)


def described_by(tag):
    return tag["aria-describedby"].split()


class TestFormsetErrors:
    @pytest.mark.parametrize("layout", LAYOUTS)
    def test_a_field_error_is_in_its_form_s_unit_and_describes_the_input(
        self, draw, layout
    ):
        lines = [{"name": "a"}, {"name": "", "quantity": "1"}, {"name": "c"}]

        soup, formset, units = draw_ruled(draw, layout, lines)

        field = formset.forms[1]["name"]
        error = units[1].find(id=field.auto_id + "_error")
        assert error is not None
        assert REQUIRED in error.get_text()
        assert error["id"] in described_by(
            units[1].find(attrs={"name": field.html_name})
        )
        assert occurrences(soup, REQUIRED) == 1
        assert not any(REQUIRED in unit.get_text() for unit in (units[0], units[2]))

    @pytest.mark.parametrize("layout", LAYOUTS)
    def test_a_form_wide_error_is_in_its_form_s_unit(self, draw, layout):
        lines = [{"name": "a"}, {"name": "b"}, {"name": "whole"}]

        soup, formset, units = draw_ruled(draw, layout, lines)

        assert WHOLE in units[2].get_text()
        assert occurrences(soup, WHOLE) == 1
        assert not any(WHOLE in unit.get_text() for unit in units[:2])

    def test_a_row_s_form_wide_error_describes_every_input_in_the_row(self, draw):
        lines = [{"name": "a"}, {"name": "b"}, {"name": "whole"}]

        soup, formset, units = draw_ruled(draw, "table", lines)

        prefix = formset.forms[2].prefix
        error = units[2].find(id=prefix + "_errors")
        assert error["role"] == "alert"
        assert WHOLE in error.get_text()
        assert error.find_parent("td") is units[2].find("td")
        inputs = units[2].find_all(
            ["input", "select", "textarea"], type=lambda t: t != "hidden"
        )
        assert inputs
        for tag in inputs:
            assert prefix + "_errors" in described_by(tag)
        for unit in units[:2]:
            for tag in unit.find_all(attrs={"aria-describedby": True}):
                assert not any(id_.endswith("_errors") for id_ in described_by(tag))
        assert len(soup.find("tbody").find_all("tr")) == 3

    def test_a_row_s_input_keeps_its_own_help_text_and_error_with_the_row_s(self, draw):
        lines = [{"name": "a"}, {"name": "b"}, {"name": "whole", "quantity": ""}]

        soup, formset, units = draw_ruled(draw, "table", lines)

        form = formset.forms[2]
        for field in form.visible_fields():
            tag = units[2].find(attrs={"name": field.html_name})
            expected = [field.auto_id + "_helptext"] if field.help_text else []
            expected += [field.auto_id + "_error"] if field.errors else []
            expected.append(form.prefix + "_errors")
            assert described_by(tag) == expected

    @pytest.mark.parametrize("layout", LAYOUTS)
    def test_a_hidden_field_s_error_is_with_its_form(self, draw, layout):
        lines = [{"name": "a"}, {"name": "b"}, {"name": "c", "ref": "bad"}]

        soup, formset, units = draw_ruled(draw, layout, lines)

        assert REFUSED in units[2].get_text()
        assert occurrences(soup, REFUSED) == 1

    @pytest.mark.parametrize("layout", LAYOUTS)
    def test_a_formset_wide_error_is_drawn_once_outside_every_unit(self, draw, layout):
        lines = [{"name": "a", "quantity": "6"}, {"name": "b", "quantity": "6"}, {}]

        soup, formset, units = draw_ruled(draw, layout, lines)

        alerts = soup.find_all(attrs={"role": "alert"})
        assert len(alerts) == 1
        assert TOO_MUCH in alerts[0].get_text()
        assert not any(unit in alerts[0].parents for unit in units)

    @pytest.mark.parametrize("layout", LAYOUTS)
    def test_every_message_is_drawn_exactly_once_with_all_three_kinds(
        self, draw, layout
    ):
        lines = [*ALL_THREE[:2], {"name": "whole", "ref": "bad"}]

        soup, formset, units = draw_ruled(draw, layout, lines)

        assert formset.non_form_errors()
        for message in (REQUIRED, WHOLE, TOO_MUCH, REFUSED):
            assert occurrences(soup, message) == 1, message
        assert TOO_MUCH not in "".join(unit.get_text() for unit in units)

    @pytest.mark.parametrize("layout", LAYOUTS)
    def test_no_alert_and_no_row_description_without_errors(
        self, draw, plain_formset, layout
    ):
        unbound = plain_formset()
        valid = RuledLineFormSet(ruled_data(*SOUND))

        for formset in (unbound, valid):
            soup = draw(TAG, formset=formset, helper=layout_helper(layout))

            assert formset.is_bound is (formset is valid)
            assert soup.find(attrs={"role": "alert"}) is None
            assert soup.find("tr", attrs={"aria-describedby": True}) is None

    @pytest.mark.parametrize("layout", LAYOUTS)
    def test_a_message_holding_markup_is_escaped(self, draw, layout):
        lines = [{"name": "a", "quantity": "6"}, {"name": "b", "quantity": "6"}, {}]

        soup, _, _ = draw_ruled(
            draw, layout, lines, formset_class=MarkupRuledLineFormSet
        )

        assert soup.find("script") is None
        assert "<script>alert(1)</script>" in soup.find(attrs={"role": "alert"}).text

    @pytest.mark.parametrize("layout", LAYOUTS)
    def test_a_forms_own_message_and_a_label_holding_markup_are_escaped(
        self, draw, layout
    ):
        lines = [{"name": "a"}, {"name": "whole"}]

        soup, _, units = draw_ruled(
            draw, layout, lines, formset_class=MarkupLineFormSet
        )

        assert soup.find("script") is None
        assert MarkupLineForm.refusal in units[1].get_text()

    @pytest.mark.parametrize("layout", LAYOUTS)
    def test_damaged_management_data_draws_the_formset_wide_error_alone(
        self, draw, layout
    ):
        formset = RuledLineFormSet({"form-0-name": "a"})

        soup = draw(TAG, formset=formset, helper=layout_helper(layout))

        assert len(soup.find_all(attrs={"role": "alert"})) == 1
        assert soup.find("ul") is None
        for name in MANAGEMENT:
            assert len(soup.find_all(attrs={"name": formset.add_prefix(name)})) == 1

    @pytest.mark.parametrize("layout", LAYOUTS)
    def test_no_spare_empty_form_is_drawn(self, draw, layout):
        formset = OrderedLineFormSet()

        soup = draw(TAG, formset=formset, helper=layout_helper(layout))

        names = [tag["name"] for tag in soup.find_all(attrs={"name": True})]
        assert not [name for name in names if "__prefix__" in name]

    @pytest.mark.parametrize("layout", LAYOUTS)
    def test_no_error_is_drawn_when_the_helper_turns_errors_off(self, draw, layout):
        soup, _, _ = draw_ruled(draw, layout, ALL_THREE, form_show_errors=False)

        assert soup.find(attrs={"role": "alert"}) is None
        for message in (REQUIRED, WHOLE, TOO_MUCH):
            assert occurrences(soup, message) == 0, message
        assert soup.find("tr", attrs={"aria-describedby": True}) is None

    @pytest.mark.parametrize("layout", LAYOUTS)
    def test_the_formset_error_title_is_drawn_when_set(self, draw, layout):
        lines = [{"name": "a", "quantity": "6"}, {"name": "b", "quantity": "6"}, {}]

        soup, _, _ = draw_ruled(draw, layout, lines, formset_error_title="Mind this")

        assert "Mind this" in soup.find(attrs={"role": "alert"}).get_text()

    @pytest.mark.parametrize("layout", LAYOUTS)
    def test_no_title_is_drawn_when_none_is_set(self, draw, layout):
        lines = [{"name": "a", "quantity": "6"}, {"name": "b", "quantity": "6"}, {}]

        soup, _, _ = draw_ruled(draw, layout, lines)

        assert len(soup.find(attrs={"role": "alert"}).find_all("p")) == 1

    def test_the_filter_draws_the_formset_wide_errors_once_in_the_stacked_layout(
        self, draw
    ):
        formset = RuledLineFormSet(ruled_data(*ALL_THREE))

        soup = draw("{{ formset|crispy }}", formset=formset)

        assert occurrences(soup, TOO_MUCH) == 1

    def test_the_errors_filter_draws_the_formset_wide_errors_alone(self, draw):
        formset = RuledLineFormSet(ruled_data(*ALL_THREE))

        soup = draw("{{ formset|as_crispy_errors }}", formset=formset)

        assert len(soup.find_all(attrs={"role": "alert"})) == 1
        assert occurrences(soup, TOO_MUCH) == 1
        for message in (REQUIRED, WHOLE):
            assert occurrences(soup, message) == 0
        assert soup.find(attrs={"name": True}) is None


NAMED = [{"name": "a"}, {"name": "b"}, {"name": "c"}]


def drawn_inputs(soup, formset, index, suffix):
    return soup.find_all(attrs={"name": formset.forms[index].add_prefix(suffix)})


def posted_lines(draw, posted, layout, formset, lines):
    data = posted(draw(TAG, formset=formset, helper=layout_helper(layout)))
    for index, line in enumerate(lines):
        for name, value in line.items():
            data[formset.forms[index].add_prefix(name)] = value
    return data


class TestDeleteAndOrder:
    @pytest.mark.parametrize("layout", LAYOUTS)
    def test_the_delete_input_is_a_checkbox_and_the_order_input_a_number_input(
        self, draw, layout
    ):
        formset = OrderedLineFormSet()

        soup = draw(TAG, formset=formset, helper=layout_helper(layout))

        for index in range(3):
            (delete,) = drawn_inputs(soup, formset, index, "DELETE")
            (order,) = drawn_inputs(soup, formset, index, "ORDER")
            assert delete["type"] == "checkbox"
            assert "checkbox" in delete["class"]
            assert order["type"] == "number"
            assert "input" in order["class"]

    def test_in_the_table_each_has_a_heading_and_an_aria_label(self, draw):
        formset = OrderedLineFormSet()

        soup = draw(TAG, formset=formset, helper=layout_helper("table"))

        headings = soup.find("thead").find_all("th")
        assert len(headings) == len(formset.forms[0].visible_fields())
        for suffix in ("DELETE", "ORDER"):
            label = str(formset.forms[0][suffix].label)
            assert any(label in heading.get_text() for heading in headings)
            inputs = [
                found
                for index in range(len(formset.forms))
                for found in drawn_inputs(soup, formset, index, suffix)
            ]
            assert len(inputs) == len(formset.forms)
            assert all(found["aria-label"] == label for found in inputs)

    @pytest.mark.parametrize("layout", LAYOUTS)
    def test_the_ticked_delete_input_reports_that_form_and_no_other(
        self, draw, posted, layout
    ):
        formset = OrderedLineFormSet()
        data = posted_lines(draw, posted, layout, formset, NAMED)
        data[formset.forms[1].add_prefix("DELETE")] = "on"

        bound = OrderedLineFormSet(data)

        assert bound.is_valid(), bound.errors
        assert bound.deleted_forms == [bound.forms[1]]

    @pytest.mark.parametrize("layout", LAYOUTS)
    def test_the_order_values_are_read_back_in_the_given_order(
        self, draw, posted, layout
    ):
        formset = OrderedLineFormSet()
        orders = ["2", "3", "1"]
        lines = [
            {**line, "ORDER": order} for line, order in zip(NAMED, orders, strict=True)
        ]
        data = posted_lines(draw, posted, layout, formset, lines)

        bound = OrderedLineFormSet(data)

        assert bound.is_valid(), bound.errors
        assert bound.ordered_forms == [bound.forms[2], bound.forms[0], bound.forms[1]]

    @pytest.mark.parametrize("layout", LAYOUTS)
    def test_extra_forms_have_no_delete_input_when_extras_cannot_be_deleted(
        self, draw, layout
    ):
        initial = [{"name": "a"}, {"name": "b"}]
        formset = KeptLineFormSet(initial=initial)

        soup = draw(TAG, formset=formset, helper=layout_helper(layout))

        assert len(formset.forms) == 3
        assert [len(drawn_inputs(soup, formset, i, "DELETE")) for i in range(3)] == [
            1,
            1,
            0,
        ]
        assert [len(drawn_inputs(soup, formset, i, "ORDER")) for i in range(3)] == [
            1,
            1,
            1,
        ]

    def test_every_table_row_has_as_many_cells_as_there_are_headings(self, draw):
        formset = KeptLineFormSet(initial=[{"name": "a"}, {"name": "b"}])

        soup = draw(TAG, formset=formset, helper=layout_helper("table"))

        headings = soup.find("thead").find_all("th")
        rows = soup.find("tbody").find_all("tr")
        assert len(rows) == 3
        assert [len(row.find_all("td")) for row in rows] == [len(headings)] * 3

    @pytest.mark.parametrize("layout", LAYOUTS)
    def test_a_form_marked_for_deletion_keeps_its_delete_input_ticked_when_drawn_again(
        self, draw, posted, layout
    ):
        formset = OrderedLineFormSet()
        lines = [{"name": "a"}, {"name": "", "quantity": "1"}, {"name": "c"}]
        data = posted_lines(draw, posted, layout, formset, lines)
        data[formset.forms[0].add_prefix("DELETE")] = "on"
        failed = OrderedLineFormSet(data)

        soup = draw(TAG, formset=failed, helper=layout_helper(layout))

        assert not failed.is_valid()
        (marked,) = drawn_inputs(soup, failed, 0, "DELETE")
        (unmarked,) = drawn_inputs(soup, failed, 2, "DELETE")
        assert marked.has_attr("checked")
        assert not unmarked.has_attr("checked")


class TestFormsetDocumentedBehaviour:
    @pytest.mark.parametrize("layout", LAYOUTS)
    def test_a_post_formset_with_no_form_element_still_draws_one_csrf_input(
        self, draw, plain_formset, layout
    ):
        soup = draw(TAG, formset=plain_formset(), helper=layout_helper(layout))

        assert soup.find("form") is None
        assert len(soup.find_all("input", attrs={"name": "csrfmiddlewaretoken"})) == 1

    @pytest.mark.parametrize("layout", LAYOUTS)
    def test_a_form_marked_for_deletion_still_draws_the_error_of_an_invalid_field(
        self, draw, layout
    ):
        lines = [
            {"name": "a"},
            {"name": "", "quantity": "1", "DELETE": "on"},
            {"name": "c"},
        ]

        soup, formset, units = draw_ruled(
            draw, layout, lines, formset_class=OrderedLineFormSet
        )

        field = formset.forms[1]["name"]
        error = units[1].find(id=field.auto_id + "_error")
        assert error is not None
        assert occurrences(soup, REQUIRED) == 1


def stated(**choices):
    helper = formset_helper(form_tag=False)
    helper.daisyui = FormChoices(**choices)
    return helper


def panels(soup):
    return soup.find_all("fieldset", recursive=True, class_="bg-base-200")


def legend_text(panel):
    return panel.find("legend").get_text(" ", strip=True)


def toggle_of(panel):
    return panel.find("input", type="checkbox", class_="peer")


def sent(*lines):
    return RuledLineFormSet(ruled_data(*lines))


class TestStackedFormsOptions:
    def test_open_on_forms_that_are_not_collapsible_raises(self):
        with pytest.raises(ValueError, match="collapsible"):
            StackedForms(legend="Line", open=True)

    def test_collapsible_forms_with_no_legend_raise(self):
        with pytest.raises(ValueError, match="legend"):
            StackedForms(collapsible=True)


class TestTablePanelOptions:
    def test_open_on_a_table_that_is_not_collapsible_raises(self):
        with pytest.raises(ValueError, match="collapsible"):
            TablePanel(legend="Lines", open=True)

    def test_a_collapsible_table_with_no_legend_raises(self):
        with pytest.raises(ValueError, match="legend"):
            TablePanel(collapsible=True)


@pytest.mark.django_db
class TestStackedPanels:
    @pytest.mark.parametrize("source", SOURCES)
    def test_with_nothing_stated_each_form_is_a_panel_with_no_legend(
        self, draw, plain_formset, source
    ):
        formset = plain_formset()

        soup = draw(source, formset=formset)

        for index in range(3):
            panel = container_of(soup, formset, index)
            assert panel.find("legend") is None
            assert toggle_of(panel) is None

    def test_the_legend_is_numbered_by_the_form_s_place(self, draw, plain_formset):
        soup = draw(
            TAG,
            formset=plain_formset(),
            helper=stated(forms=StackedForms(legend="Line {{ number }}")),
        )

        assert [legend_text(panel) for panel in panels(soup)] == [
            "Line 1",
            "Line 2",
            "Line 3",
        ]

    def test_the_legend_can_read_a_value_of_the_form(self, draw):
        formset = RuledLineFormSet(initial=[{"name": "Pens"}, {"name": "Ink"}])
        legend = '{{ form.name.value|default:"New line" }}'

        soup = draw(
            TAG, formset=formset, helper=stated(forms=StackedForms(legend=legend))
        )

        assert [legend_text(panel) for panel in panels(soup)] == [
            "Pens",
            "Ink",
            "New line",
            "New line",
            "New line",
        ]

    def test_a_value_in_the_legend_is_escaped(self, draw):
        formset = RuledLineFormSet(initial=[{"name": "<b>Pens</b>"}])

        soup = draw(
            TAG,
            formset=formset,
            helper=stated(forms=StackedForms(legend="{{ form.name.value }}")),
        )

        assert panels(soup)[0].find("legend").find("b") is None
        assert legend_text(panels(soup)[0]) == "<b>Pens</b>"

    def test_the_statement_on_the_formset_s_helper_reaches_the_filter(
        self, draw, plain_formset
    ):
        formset = plain_formset()
        formset.helper = stated(forms=StackedForms(legend="Line {{ number }}"))

        soup = draw("{{ formset|crispy }}", formset=formset)

        assert legend_text(panels(soup)[0]) == "Line 1"

    def test_collapsible_forms_start_closed(self, draw, plain_formset):
        forms = StackedForms(legend="Line {{ number }}", collapsible=True)

        soup = draw(TAG, formset=plain_formset(), helper=stated(forms=forms))

        toggles = [toggle_of(panel) for panel in panels(soup)]
        assert all(toggles)
        assert not any(toggle.has_attr("checked") for toggle in toggles)

    def test_collapsible_forms_start_open_when_asked(self, draw, plain_formset):
        forms = StackedForms(legend="Line {{ number }}", collapsible=True, open=True)

        soup = draw(TAG, formset=plain_formset(), helper=stated(forms=forms))

        assert all(toggle_of(panel).has_attr("checked") for panel in panels(soup))

    def test_each_legend_opens_its_own_form(self, draw, plain_formset):
        formset = plain_formset()
        forms = StackedForms(legend="Line {{ number }}", collapsible=True)

        soup = draw(TAG, formset=formset, helper=stated(forms=forms))

        ids = []
        for index, form in enumerate(formset.forms):
            panel = container_of(soup, formset, index)
            toggle = toggle_of(panel)
            assert panel.find("label", attrs={"for": toggle["id"]})
            assert toggle["id"].startswith(form.prefix + "-")
            ids.append(toggle["id"])
        assert len(set(ids)) == len(ids)

    @pytest.mark.parametrize(
        "line",
        [
            pytest.param({"name": "Pens", "quantity": "many"}, id="field error"),
            pytest.param({"name": "whole"}, id="form-wide error"),
        ],
    )
    def test_a_form_holding_an_error_is_drawn_open_and_marked(self, draw, line):
        formset = sent({"name": "Ink"}, line, {"name": "Paper"})
        forms = StackedForms(legend="Line {{ number }}", collapsible=True)

        soup = draw(TAG, formset=formset, helper=stated(forms=forms))

        toggles = [toggle_of(panel) for panel in panels(soup)]
        assert [toggle.has_attr("checked") for toggle in toggles] == [
            False,
            True,
            False,
        ]
        described = soup.find(id=toggles[1]["aria-describedby"])
        assert described is not None
        assert described.has_attr("hidden")
        assert not toggles[0].has_attr("aria-describedby")


@pytest.mark.django_db
class TestTablePanel:
    @pytest.mark.parametrize("helper", [table_helper, lambda: stated()])
    def test_the_table_is_drawn_inside_one_panel(self, draw, plain_formset, helper):
        built = helper()
        built.template = TABLE

        soup = draw(TAG, formset=plain_formset(), helper=built)

        table = soup.find("table")
        assert len(panels(soup)) == 1
        assert table.find_parent("fieldset") is panels(soup)[0]

    def test_no_forms_draws_no_panel(self, draw, no_forms_formset):
        helper = stated(table=TablePanel(legend="Lines"))
        helper.template = TABLE

        soup = draw(TAG, formset=no_forms_formset(), helper=helper)

        assert panels(soup) == []

    def test_the_legend_can_read_the_formset(self, draw):
        helper = stated(
            table=TablePanel(legend="Lines ({{ formset.initial_form_count }})")
        )
        helper.template = TABLE
        formset = RuledLineFormSet(initial=[{"name": "Pens"}, {"name": "Ink"}])

        soup = draw(TAG, formset=formset, helper=helper)

        assert legend_text(panels(soup)[0]) == "Lines (2)"

    @pytest.mark.parametrize("open_", [False, True])
    def test_a_collapsible_table_starts_as_asked(self, draw, plain_formset, open_):
        helper = stated(table=TablePanel(legend="Lines", collapsible=True, open=open_))
        helper.template = TABLE

        soup = draw(TAG, formset=plain_formset(), helper=helper)

        assert toggle_of(panels(soup)[0]).has_attr("checked") is open_

    def test_a_table_holding_an_error_in_any_row_is_drawn_open_and_marked(self, draw):
        helper = stated(table=TablePanel(legend="Lines", collapsible=True))
        helper.template = TABLE
        formset = sent({"name": "Ink"}, {"name": "Pens", "quantity": "many"})

        soup = draw(TAG, formset=formset, helper=helper)

        toggle = toggle_of(panels(soup)[0])
        assert toggle.has_attr("checked")
        assert soup.find(id=toggle["aria-describedby"]).has_attr("hidden")

    def test_the_statement_on_the_formset_s_helper_is_read(self, draw, plain_formset):
        formset = plain_formset()
        formset.helper = stated(table=TablePanel(legend="Lines"))
        formset.helper.template = TABLE

        soup = draw("{% crispy formset %}", formset=formset)

        assert legend_text(panels(soup)[0]) == "Lines"
