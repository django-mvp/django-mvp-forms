from tests.legibility.__main__ import main
from tests.legibility.catalogue import Catalogue
from tests.legibility.exceptions import KnownExceptions
from tests.legibility.themes import Themes


class TestMain:
    def test_it_prints_the_table_the_readme_holds_and_each_dimmed_pairing(self, capsys):
        themes = Themes.shipped()
        measurements = Catalogue.measurements()

        main()
        printed = capsys.readouterr().out

        assert KnownExceptions.published(printed) == KnownExceptions.found(
            measurements, themes
        )
        after = printed.split(KnownExceptions.END, 1)[1].splitlines()
        dimmed = KnownExceptions.dimmed(measurements, themes)
        assert dimmed
        for name, ratios in dimmed.items():
            assert name in after
            line = after[after.index(name) + 1]
            assert all(
                f"{theme} {ratio:.2f}" in line for theme, ratio in ratios.items()
            )
