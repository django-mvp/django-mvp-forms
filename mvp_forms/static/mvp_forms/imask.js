// Applies IMask to every input a mask widget draws. The widget writes its
// options on the input as JSON in data-imask. The page loads IMask itself, and
// on a page without it this script does nothing.
(function () {
  "use strict";

  // The start-up this script shares with the others, which the widget's media
  // names before it.
  if (!window.mvpForms) {
    console.error("mvp-forms: load mvp_forms/controls.js before imask.js.");
    return;
  }

  // A page may hold this script once for each form on it. Only the first acts.
  if (window.mvpFormsImask) return;
  window.mvpFormsImask = true;

  const SELECTOR = "input[data-imask]";
  const EVENT = "mvp-forms:imask";
  const masked = new WeakMap();
  // The listener each masked input put on its form, to take off again.
  const sending = new WeakMap();
  // What aborts the listeners a partial date's mask put on its own input.
  const holds = new WeakMap();
  // Inputs left unmasked, holding a value their mask would change.
  const waiting = new WeakSet();

  // A definition is an expression written as text, or an object holding the
  // expression and a placeholder character. A built-in definition has no
  // expression written, and IMask holds it.
  function definition(character, written) {
    const { mask, ...rest } = typeof written === "string" ? { mask: written } : written;
    const builtIn = window.IMask.MaskedPattern.InputDefinition.DEFAULT_DEFINITIONS;
    return { ...rest, mask: mask === undefined ? builtIn[character] : new RegExp(mask) };
  }

  function block(written) {
    const { kind, ...rest } = written;
    if (kind === "range") return { mask: window.IMask.MaskedRange, ...rest };
    if (kind === "enum") return { mask: window.IMask.MaskedEnum, ...rest };
    return rest;
  }

  const { daysIn, limit } = window.mvpForms;

  // A number range whose first digit, when it can only be the whole part, is
  // given its leading zero: 4 as a month is 04.
  function paddedRange(first) {
    return class extends window.IMask.MaskedRange {
      _appendCharRaw(character, flags) {
        if (this.value === "" && character >= first && character <= "9") {
          return super
            ._appendCharRaw("0", flags)
            .aggregate(super._appendCharRaw(character, flags));
        }
        return super._appendCharRaw(character, flags);
      }
    };
  }

  // The lowest and highest number a part cut off after some digits could still
  // become, given how many digits it has when whole.
  function reach(typed, digits, lowest, highest) {
    if (!typed) return [lowest, highest];
    const room = Math.pow(10, digits - typed.length);
    const from = Number(typed) * room;
    return [Math.max(from, lowest), Math.min(from + room - 1, highest)];
  }

  // A pasted date whose month or day is one digit, given its leading zeros.
  // Text that is more than one character and is not made of digits and hyphens
  // is not a date in any notation the mask knows, and none of it is taken.
  function padPasted(text) {
    if (text.length > 1 && !/^[0-9-]+$/.test(text)) return "";
    if (!/^[0-9]{4}-[0-9]{1,2}(-[0-9]{1,2})?$/.test(text)) return text;
    return text
      .split("-")
      .map((part) => (part.length === 1 ? "0" + part : part))
      .join("-");
  }

  // The letters a partial date shows for an open year, month and day. The
  // widget writes them when its language spells the shape with others.
  const LETTERS = ["Y", "M", "D"];

  // A pattern matching any one of the letters.
  function openPositions(letters) {
    return new RegExp("[" + letters.join("").replace(/[\\\]^-]/g, "\\$&") + "]", "g");
  }

  // A year, then a month and a day a person may leave off. A digit is refused
  // when no month, no day of the month typed, or no date the field accepts
  // could follow from it.
  function partialDate(resolution, min, max, letters) {
    const Range = window.IMask.MaskedRange;
    const earliest = min ? limit(min, false) : 0;
    const latest = max ? limit(max, true) : Infinity;
    const [year, month, day] = letters;
    const positions = openPositions(letters);
    const started = new RegExp(positions.source + "[0-9]");
    return {
      mask: { year: "Y", month: "Y-M", day: "Y-M-D" }[resolution || "day"],
      lazy: false,
      overwrite: true,
      blocks: {
        Y: { mask: Range, from: 1, to: 9999, maxLength: 4, placeholderChar: year },
        M: { mask: paddedRange("2"), from: 1, to: 12, maxLength: 2, placeholderChar: month },
        D: { mask: paddedRange("4"), from: 1, to: 31, maxLength: 2, placeholderChar: day },
      },
      prepare: padPasted,
      validate: function (value) {
        const parts = value.split("-");
        // A part with an open position before a digit is still being filled in.
        if (parts.some((part) => started.test(part))) return true;
        const [typedYear, typedMonth, typedDay] = parts.map((part) => part.replace(positions, ""));
        const years = reach(typedYear, 4, 1, 9999);
        const months = reach(typedMonth, 2, 1, 12);
        const length =
          typedMonth && typedMonth.length === 2
            ? daysIn(Number(typedYear), Number(typedMonth))
            : 31;
        const days = reach(typedDay, 2, 1, length);
        if (months[0] > months[1] || days[0] > days[1]) return false;
        const first = years[0] * 10000 + months[0] * 100 + days[0];
        const last = years[1] * 10000 + months[1] * 100 + days[1];
        return last >= earliest && first <= latest;
      },
    };
  }

  // A number as it is typed, with bounds IMask is never handed: IMask changes a
  // value outside its bounds on every commit, and what a person typed is what
  // is posted. The value is refused when nothing that can still be typed after
  // it lies between the bounds. Values are counted in units of 10^-scale.
  function coordinate(options) {
    const { min, max, scale = 6, radix = ".", ...rest } = options;
    const unit = Math.pow(10, scale);
    const lowest = min === undefined ? -Infinity : Math.round(min * unit);
    const highest = max === undefined ? Infinity : Math.round(max * unit);
    return {
      mask: Number,
      scale: scale,
      radix: radix,
      // A stored 51.507400 is kept as it is written, so the mask takes it.
      normalizeZeros: false,
      ...rest,
      validate: function (value) {
        const negative = value.startsWith("-");
        const text = negative ? value.slice(1) : value;
        if (value === "") return true;
        if (text === "") return lowest < 0;
        // Only digits and one decimal mark are a number on its way.
        const parts = text.split(radix);
        if (parts.length > 2 || !parts.every((part) => /^[0-9]*$/.test(part))) {
          return false;
        }
        // The sign mirrors the interval, so only a size is compared.
        const from = Math.max(negative ? -highest : lowest, 0);
        const to = negative ? -lowest : highest;
        if (to < 0) return false;
        if (text.includes(radix)) {
          const [whole, fraction] = text.split(radix);
          const digits = fraction.slice(0, scale);
          const first = Number(whole || "0") * unit + Number(digits.padEnd(scale, "0") || "0");
          const last = first + Math.max(unit / Math.pow(10, digits.length), 1) - 1;
          return first <= to && last >= from;
        }
        // The whole part with nothing after it is itself, with any decimal
        // places, and every number it begins.
        let first = Number(text) * unit;
        let last = first + unit - 1;
        for (;;) {
          if (first <= to && last >= from) return true;
          if (first > to || first === 0) return false;
          first *= 10;
          last = (last + 1) * 10 - 1;
        }
      },
    };
  }

  function build(written) {
    const { kind, definitions, blocks, flags, ...rest } = written;
    if (kind === "coordinate") return coordinate(rest);
    if (kind === "partial-date") {
      return partialDate(rest.resolution, rest.min, rest.max, rest.letters || LETTERS);
    }
    if (kind === "regex") return { mask: new RegExp(rest.mask, flags) };
    if (kind === "number") return { mask: Number, ...rest };
    if (kind === "dynamic") return { mask: rest.mask.map(build) };
    if (definitions) {
      rest.definitions = Object.fromEntries(
        Object.entries(definitions).map(([character, value]) => [
          character,
          definition(character, value),
        ]),
      );
    }
    if (blocks) {
      rest.blocks = Object.fromEntries(
        Object.entries(blocks).map(([name, value]) => [name, block(value)]),
      );
    }
    return rest;
  }

  // The entry the form should hold for a masked input, or undefined to leave
  // the browser's own. The browser's stands whenever the mask is out of step
  // with the input, as it is after a reset or a value a script assigned.
  function entry(input, mask) {
    if (input.value !== mask.displayValue) return undefined;
    // A placeholder nothing was typed into is not a value.
    if (mask.masked.rawInputValue === "") return "";
    // A display character hides what was typed, and a pattern inside a list of
    // masks hides its display character from the outer mask.
    return mask.value === input.value ? undefined : mask.value;
  }

  // A partial date as it is sent: open positions are left off, and so are the
  // parts nothing was typed into.
  function bare(shown, letters) {
    return shown
      .split("-")
      .map((part) => part.replace(openPositions(letters), ""))
      .join("-")
      .replace(/-+$/, "");
  }

  // Whether the mask keeps what the input holds as it is.
  function takes(options, value, letters) {
    const tried = window.IMask.createMask(options);
    tried.resolve(value);
    return (letters ? bare(tried.value, letters) : tried.value) === value;
  }

  // A change inside a partial date never alters a part the person did not
  // touch. Typing writes over the positions it reaches and removes nothing.
  // When the text outside the range an edit may touch is different from what
  // it was, as after a deletion that would move a digit into another part,
  // the mask goes back to the state and selection it held.
  function hold(input, mask, letters, signal) {
    let held = null;
    input.addEventListener("beforeinput", function (event) {
      const selection = [input.selectionStart, input.selectionEnd];
      let [start, end] = selection;
      const deleting = event.inputType.startsWith("delete");
      if (deleting && start === end) {
        // A deletion beside a hyphen reaches the digit on the far side of it.
        if (event.inputType.endsWith("Backward")) start -= 2;
        else end += 2;
      } else if (!deleting) {
        // Typing over a selection that stops short of the end writes over it
        // from its start, one position at a time, and removes nothing.
        if (start !== end && end < input.value.length && event.data) {
          mask.cursorPos = start;
          end = start;
        }
        // The edit may also skip a hyphen and pad a digit.
        end = Math.max(end, start + (event.data ? event.data.length : 1) + 2);
      }
      held = {
        value: input.value,
        state: mask.masked.state,
        selection: selection,
        start: start,
        end: end,
      };
    }, { signal: signal });
    input.addEventListener("input", function () {
      const before = held;
      held = null;
      if (!before) return;
      const now = input.value;
      const same = function (from, to) {
        return before.value.slice(from, to) === now.slice(from, to);
      };
      if (same(0, Math.max(before.start, 0)) && same(before.end)) return;
      mask.masked.state = before.state;
      mask.updateControl();
      input.setSelectionRange(...before.selection);
    }, { signal: signal });
    // The open positions are shown while the person is in the input, and the
    // caret waits at the first of them. Outside the input it holds the partial
    // date alone, so an empty one is empty.
    input.addEventListener("focus", function () {
      mask.updateOptions({ lazy: false });
      const first = input.value.search(openPositions(letters));
      if (first !== -1) mask.cursorPos = first;
    }, { signal: signal });
    input.addEventListener("blur", function () {
      mask.updateOptions({ lazy: true });
    }, { signal: signal });
    mask.updateOptions({ lazy: document.activeElement !== input });
  }

  // A partial date mask cuts a value it does not take, such as 2021-02-30, down
  // to what it does, and a coordinate mask cuts places past its scale. The
  // input shows the whole value until the person has changed it to one the mask
  // takes, and no scan of the page masks it before.
  function wait(input) {
    waiting.add(input);
    input.addEventListener(
      "input",
      function () {
        waiting.delete(input);
        apply(input);
      },
      { once: true },
    );
  }

  function apply(input) {
    if (!window.IMask || masked.has(input) || waiting.has(input)) return;
    let mask;
    let letters = null;
    const holding = new AbortController();
    try {
      const written = JSON.parse(input.dataset.imask);
      const options = build(written);
      const partial = written.kind === "partial-date";
      if (partial) letters = written.letters || LETTERS;
      if (
        (partial || written.kind === "coordinate") &&
        !takes(options, input.value, letters)
      ) {
        wait(input);
        return;
      }
      mask = window.IMask(input, options);
      if (letters) hold(input, mask, letters, holding.signal);
    } catch (error) {
      // Options IMask refuses cost this input its mask and no other input.
      console.error(input, error);
      return;
    }
    masked.set(input, mask);
    const form = input.form;
    if (form) {
      const send = function (event) {
        if (input.form !== form || !input.name || input.matches(":disabled")) return;
        // A partial date is sent without the open positions it shows.
        const value = letters ? bare(input.value, letters) : entry(input, mask);
        if (value !== undefined) event.formData.set(input.name, value);
      };
      form.addEventListener("formdata", send);
      sending.set(input, { form: form, send: send });
    }
    holds.set(input, holding);
    input.dispatchEvent(
      new CustomEvent(EVENT, { bubbles: true, detail: { mask: mask } }),
    );
  }

  // An input that leaves the page lets go of its mask and of the listener it
  // put on its form. One put back is masked again.
  function release(input) {
    waiting.delete(input);
    const held = sending.get(input);
    if (held) held.form.removeEventListener("formdata", held.send);
    sending.delete(input);
    if (holds.has(input)) holds.get(input).abort();
    holds.delete(input);
    const mask = masked.get(input);
    if (mask) mask.destroy();
    masked.delete(input);
  }

  window.mvpForms.whenAdded(SELECTOR, apply, release);
})();
