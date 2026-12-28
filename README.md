# Word Garden

A work-in-progress Anki desktop add-on with a playful, pastel dashboard.

The preview replaces the deck browser with a dashboard containing the standard
deck tree, a sidebar for common Anki actions, and a 112-day activity view.
The deck overview, reviewer, and card templates still use Anki's normal UI.

## Status

This is an early personal prototype, tested on Windows with a local Anki
installation. It may need adjustments for other Anki versions or operating
systems. The activity view currently uses local calendar days rather than
Anki's configurable day boundary, and the Sync button has not been manually
verified. Other add-ons that replace the deck browser may conflict; disable
them when trying Word Garden.

## Install for development

1. Download or clone this repository.
2. Create an Anki add-on folder named `word_garden_preview` in Anki's add-on
   directory and copy `word_garden/__init__.py` into that folder.
3. Disable other deck-browser replacements, such as Onigiri, and restart Anki.

To return to the previous appearance, disable Word Garden Preview in
**Tools → Add-ons**, enable the previous add-on if desired, and restart Anki.

`anki-pop-mockup.html` is a standalone design mockup with sample data; it is
not connected to Anki.

## License

No license has been selected yet. Public availability alone does not grant
permission to reuse or redistribute the code.
