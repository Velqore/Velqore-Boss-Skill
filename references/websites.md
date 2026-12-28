# Making a website

For landing pages, portfolios, product and game pages, small dashboards. Our own strength is what nobody else can put on the page: a hero object from `studio/`, a film, a game. The tools below give the page around it a shape of its own.

Main sources: Taste Skill and Garden Skills (credits in `toolbox/README.md`), boiled down and tested here.

**Contents:** 1 Before drawing · 2 The first screen · 3 The story · 4 Signs of a machine-made page · 5 Words · 6 Type, colour, pictures · 7 Movement · 8 The tools · 9 Check

## 1. Before drawing

Answer in one line each. Ask the owner only for what you cannot find or sensibly choose.

- Who comes here, and what is the **one thing** they should do?
- What is real: name, logo, prices, hours, photos, screens? A real logo and real pictures say "this brand" more than any colour does. Never draw a stand-in for a real product, and never invent numbers, customers or quotes.
- How far away are they: phone in the hand, laptop, projector?
- Five dials from 1 to 10: how unusual, how much movement, how dense, how much depends on pictures, how close to an existing brand. They decide the rest.
- A new page, one more page of an old site, or a new look? For an old site, change the least that solves the problem.

## 2. The first screen

In three seconds a stranger can say what it is and what to do next.

- One subject **or** one line of type dominates. Not both, and never three equal things.
- Largest thing at least six times the smallest text. Three text sizes are enough here.
- One short paragraph at most. Prices, captions and choices further down, unless asked for.
- The button says what happens: "Play now", "Book a table". Two to four words.
- On a phone it is composed again, not shrunk.

## 3. The story

A page is a story when its headings, read alone from top to bottom, make sense.

- Write the headings first. Between two neighbours put one word: *so, but, then, until*. If only *and* fits, reorder or join them.
- Each section answers one new question **with evidence**: a picture, a working piece, a number with a source.
- **One thing travels.** Something from the first screen comes back later in a new state (the dry river, then the full one).
- One big moment a page, where the offer changes something. Everything else stays quiet.
- A full site: about eight different sections, unless less is asked for. Two that could swap places are one too many.

## 4. Signs of a machine-made page

Leave these out unless there is a reason you can say aloud:

- centred headline, purple gradient, two buttons
- a tiny label in capitals above every heading; "01 / 02 / 03" as decoration
- three equal cards with icons in tinted squares; everything in rounded boxes
- text left, picture right, then mirrored, then again
- glow behind the product; glass on everything; cream background with a serif by habit
- one word of the headline in italics or another colour
- invented logos, ratings, "trusted by"; fake status dots, coordinates, version numbers
- the same button under five different names

Test: cover the logo. Could it be anybody's page? Then it is.

## 5. Words

- Plain words, short sentences, the reader's language. One new fact for each section.
- Say what the picture cannot show. Cut slogans and questions that only lead in.
- Errors: what happened, the smallest repair, what it touches. "Send" must send.
- Limits and price terms stand where people decide, not at the bottom.
- Samples are labelled as samples. Never invent results, hurry or proof.

## 6. Type, colour, pictures

- **Type:** choose a face for this subject, not Inter by reflex. Above 80 px: line height .88-.96, spacing -.03 to -.045 em. Keep the licence file (`OFL.txt`) next to a font.
- **Colour:** take it from the subject's material or light. A dark, a middle, a light, one accent that means "here", at most one counter colour under a tenth of the area.
- **Shapes:** decide what gets which corner radius, then stick to it. Inner radius = outer radius minus the gap.
- **Drawn things:** silhouette, one light with three tones, contact shadow, detail at three sizes. That is `references/objects-web.md` in one line.
- **Photos:** one picture carries the page. Crop for the subject, put words where the picture is quiet, one light across the set, a different crop for the phone.
- **Product screens:** a whole screen with typical data and one selected row, large enough to read.
- **Charts:** name the lines at their ends, stress one, say the finding as the title.

## 7. Movement

- First screen in within about .9 s. After that things fade in with a rise of 14-16 px, .6-.9 s, 60-90 ms apart, once.
- About a third of the sections move, the rest stand still. One curve for the page.
- One held moment, one to three screens of scrolling, with something new on every screen.
- Buttons answer in colour, they do not jump.
- Text never hides behind an animation: without scripts and with *less motion* the finished page is there.

## 8. The tools

```bash
T=toolbox/taste-skill/taste-skill/scripts
node $T/style.mjs product "storm game, two gods, play in the browser"          # a shortlist of directions
node $T/style.mjs product "storm game, two gods, play in the browser" --from calendar,playbill,field --start --type --story
node $T/sign.mjs "Rain Rally"            # the name as drawn lettering, four cuts
node $T/button.mjs "Play now"            # one button with a character
CHROME_PATH=toolbox/chrome-in-container.sh node $T/look.mjs index.html --kind product --full
```

Kinds: `site product place portfolio software dashboard`. Results land in `.taste-skill/` in the folder you stand in: work outside this repository. Read the one guide the tool names. Its texts are for English and German; check Hindi and Hinglish yourself.

- A known manner is wanted ("like Stripe Press", "like Swiss posters")? One file from `toolbox/garden-skills/skills/web-design-engineer/references/style-recipes/`. Learn the manner, never copy the brand.
- **Our part:** an object from route C as the hero (`embed/` turns by itself, `turntable.webm` is see-through), a short film as the opening, a playable game in the page (`studio/onefile.js`).
- Forms, logins and payments need a real service behind them. Say so, do not fake them.

## 9. Check

1. `look.mjs` at five widths, 1440 down to 320, then **open the pictures**. It finds overflow and tiny text, not boredom.
2. The main action with a finger, with the keyboard only, and back again.
3. Squint at it: is the order still clear? Read only the headings: is it a story?
4. Score 1-10 each: true to its idea, order, craft, usefulness, surprise. Under 7, repair the lowest first.
5. No sideways scrolling, no errors, words readable on their ground, everything there with *less motion*.
6. Hand over: what was made, what is a sample, what is missing from the owner (address, photos, prices). Putting it online needs a clear yes.
