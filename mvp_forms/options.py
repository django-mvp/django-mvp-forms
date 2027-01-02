"""The tests an option must pass for the form class to be defined."""

from collections.abc import Iterable
from decimal import Decimal
from types import UnionType
from typing import Any

__all__ = []


class Check:
    """The tests an option must pass for the form class to be defined."""

    @staticmethod
    def text(option: str, value: object) -> None:
        """Refuse a value that is not text, or is empty.

        Args:
            option: The option's name, for the message.
            value: What was stated.

        Raises:
            ValueError: The value is not text, or is empty.
        """
        if not isinstance(value, str) or not value:
            raise ValueError(f"{option} must be text and not empty, not {value!r}.")

    @staticmethod
    def character(option: str, value: object) -> None:
        """Refuse a value that is not one character of text.

        Args:
            option: The option's name, for the message.
            value: What was stated.

        Raises:
            ValueError: The value is not text of one character.
        """
        if not isinstance(value, str) or len(value) != 1:
            raise ValueError(f"{option} must be one character, not {value!r}.")

    @staticmethod
    def of_type(
        option: str,
        value: object,
        kinds: type | UnionType | tuple[type | UnionType, ...],
        wanted: str,
    ) -> None:
        """Refuse a value that is not an instance of one of the kinds.

        The error is a ``ValueError`` and not a ``TypeError``, so that every
        refusal of an option is one kind of error.

        Args:
            option: The option's name, for the message.
            value: What was stated.
            kinds: The class or classes the value must be an instance of.
            wanted: What the value should have been, for the message.

        Raises:
            ValueError: The value is not an instance of one of the kinds.
        """
        if not isinstance(value, kinds):
            raise ValueError(  # noqa: TRY004
                f"{option} must be {wanted}, not {value!r}."
            )

    @staticmethod
    def one_of(option: str, value: object, allowed: Iterable[object]) -> None:
        """Refuse a value that is not one of the values allowed.

        Booleans and other values are compared by type as well as by value, so
        ``1`` is not ``True``.

        Args:
            option: The option's name, for the message.
            value: What was stated.
            allowed: The values the option takes.

        Raises:
            ValueError: The value is not one of those allowed.
        """
        if not any(type(value) is type(each) and value == each for each in allowed):
            raise ValueError(f"{option} must be one of {allowed!r}, not {value!r}.")

    @staticmethod
    def whole_number(option: str, value: object) -> None:
        """Refuse a value that is not an ``int``, or is a boolean.

        Args:
            option: The option's name, for the message.
            value: What was stated.

        Raises:
            ValueError: The value is not a whole number.
        """
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError(  # noqa: TRY004
                f"{option} must be a whole number, not {value!r}."
            )

    @staticmethod
    def separator(option: str, value: object) -> None:
        """Refuse a value that is not one character of text, or no character.

        Args:
            option: The option's name, for the message.
            value: What was stated.

        Raises:
            ValueError: The value is not text of at most one character.
        """
        if not isinstance(value, str) or len(value) > 1:
            raise ValueError(f"{option} must be one character or empty, not {value!r}.")

    @staticmethod
    def values(option: str, value: object) -> None:
        """Refuse a value that is not a collection of values.

        Text is refused although it can be iterated, since its characters are
        never the values meant.

        Args:
            option: The option's name, for the message.
            value: What was stated.

        Raises:
            ValueError: The value is text, bytes or cannot be iterated.
        """
        if isinstance(value, str | bytes) or not isinstance(value, Iterable):
            raise ValueError(  # noqa: TRY004
                f"{option} must be a collection of values, not {value!r}."
            )

    @staticmethod
    def positive_number(option: str, value: Any) -> None:
        """Refuse a value that is not an ``int`` or ``float`` above zero.

        Args:
            option: The option's name, for the message.
            value: What was stated.

        Raises:
            ValueError: The value is not a number, is a boolean, or is not above
                zero.
        """
        Check.of_type(option, value, (int, float), "a number")
        if isinstance(value, bool) or value <= 0:
            raise ValueError(f"{option} must be a number above zero, not {value!r}.")

    @staticmethod
    def number(option: str, value: object) -> None:
        """Refuse a value that is not a finite ``int``, ``float`` or ``Decimal``.

        Args:
            option: The option's name, for the message.
            value: What was stated.

        Raises:
            ValueError: The value is not a number, or is not finite, which JSON
                cannot write.
        """
        if (
            isinstance(value, bool)
            or not isinstance(value, int | float | Decimal)
            or not Decimal(value).is_finite()
        ):
            raise ValueError(
                f"{option} must be an int, a float or a Decimal, not {value!r}."
            )
