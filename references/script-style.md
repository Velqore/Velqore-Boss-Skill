# The Boss script style: hook, dialogue, secret, request

**This is the default for every new video**, unless the owner asks for something else. The model is `examples/dadi-ka-sawaal-1` ("Yeh samundar nahi hai... yeh Dadi ki chai hai!", 40 s, approved by the owner). Keep the structure and the way people talk. Change the picture, the thing, the trouble and the joke to fit the topic.

```bash
python3 scripts/script_style.py new   <film dir> "topic"      # all 17 beats with slots (--short: 13 beats, no secret)
python3 scripts/script_style.py check <film dir>              # compare with the style, again after the voice exists
python3 scripts/script_style.py voice <film dir>              # the scene with feelings, for a dialogue voice engine
```

Contents: the idea in five lines, the hook, the 17 beats, how they talk, feelings, rhythm in numbers, other kinds of content, the secret and the request, honesty, checklist.

## The idea in five lines

1. Show the viewer something big that is **not true**, and take it away after 1.4 seconds.
2. What is really there is a small thing from **their own home**.
3. A person who has **something to lose** asks everything the viewer is thinking.
4. Every answer **makes the next question** worse, until one number and one price settle it.
5. A **secret promised at the start** is paid at the end, and the asker wants it before we ask anybody to comment.

## The hook: the false world

```
Yeh SAMUNDAR nahi hai...   yeh Dadi ki CHAI hai!
    false picture              person + thing from home
0.1 s, whispered           1.4 s, shouted, camera flies out
```

It works because three things flip in the same second: the **meaning** (sea, tea), the **size** (storm, cup) and the **feeling** (whisper, shout).

Rules:

- **The picture must lie first.** At 0.0 s everything on screen supports the false reading: light, colour, sound. No kitchen in the background, no hint.
- **Words follow the picture.** First "nahi hai", so the viewer doubts, then the answer.
- **The real thing is in the viewer's house.** Tea, phone, roti, tap, gas, note, bangle.
- **The strange thing has a true link to the topic,** and the very next line says it: "Aise hi jahaaz aapki gas laate hain." If you cannot say that sentence honestly, choose another picture.
- **A giant face looks in.** The first human appears as part of the reveal, not after it.
- **A witness screams at 3 seconds** what the viewer thinks: "Haaye Ram! Meri chai mein JAHAAZ?!" The strange word stands behind the head as a giant word.
- Eleven words or less. No greeting, no topic announcement, no "kya aap jaante hain".

### A bank of hooks in the same style

Pictures only. Check the facts of the topic on the day you write.

| Topic | We see | Yeh ... nahi hai | yeh ... hai | The honest bridge |
|---|---|---|---|---|
| Gas, shipping | ship in a storm | samundar | Dadi ki chai | ships like this bring your gas |
| Chips, Taiwan | city at night from above | sheher | Dadi ka phone | this is the chip, the brain of the phone |
| Gold | a burning sun rises | sooraj | Dadi ka kangan | why its price moves |
| Wheat, bread | desert with dunes | registan | aapka aata | where the wheat comes from |
| Salt or sugar | snow mountains, an avalanche | pahaad | ek chammach namak | who sells it to whom |
| Oil | black lake under the moon | jheel | aapki gaadi ki tanki | the last drop came from far away |
| Undersea internet | a giant snake on the sea bed | saanp | aapka internet | your call runs through a cable |
| Currency | a forest from the air | jungle | aapki jeb ka note | what the note is worth outside |
| Rare earths | grey moon with craters | chaand | speaker ka magnet | who digs it up |
| Railways | the spine of a monster | haddi | railway track | what moves on it |
| Borders | cracked, dry earth | toofan ke baad ki zameen | tooti hui roti | one line, two sides |
| Monsoon | drums of war in the dark | jung | chhat par baarish | what one late week costs |
| Your product | traffic jam of red lights | traffic | aapke unread message | the thing you solve |
| Teaching | a galaxy turns | galaxy | doodh mein ek boond syahi | diffusion, seen in a glass |

Give the owner the best hook and one wildcard. Then draw the first frame before writing line two: if the still does not lie well, the hook is dead.

## The 17 beats

Start times are a share of the film, so the same shape fits 35 to 45 seconds. E = expert, A = asker.

| Beat | Start | Who | Job | In the model |
|---|---|---|---|---|
| hook | 0 % | E | false picture flips | Yeh samundar nahi hai, yeh Dadi ki chai hai! |
| witness | 8 % | A | screams what we think | Haaye Ram! Meri chai mein jahaaz?! |
| bridge | 12 % | E | laughs, gives the true link; **the secret is promised on screen** | Haan Dadi! Aise hi jahaaz aapki gas laate hain! |
| trouble | 20 % | E | the story starts: "Aur ek din..." | Aur ek din, saare jahaaz atak gaye! |
| why | 24 % | A | three tiny questions | Hain? Atak gaye? Kyun? |
| cause | 28 % | E | one strong word, one place | Jung! Hormuz ka raasta band jaisa ho gaya! |
| stake | 33 % | A | what it means for me | Arre! Toh mera chulha?! |
| way-out | 36 % | E | who did what | India ne America se gas mangwa li! |
| doubt | 41 % | A | repeats one word with a question mark | America? Itni door se? |
| number | 45 % | E | one before and after, one comparison | Hafte ka safar, ab mahine bhar ka! 6 percent se seedha 34! |
| home | 57 % | A | two words | Aur daam? |
| answer | 58 % | E | one surprising, checked fact | Delhi mein, June se wahi! 942! |
| callback | 64 % | A | joke with the thing from the hook | Toh America ko bhi chai pila de! |
| secret-question | 68 % | A | the promise comes due | Par beta, yeh video banaya kisne? |
| secret | 73 % | E | name, put in, it opens, new thing comes out | Meri Boss Skill ne! Koi bhi video daalo, camera, light, motion, awaaz, sab khol deti hai! Aur naya video bana deti hai! |
| wish | 88 % | A | she wants it first | Mujhe bhi chahiye! |
| cta | 90 % | E | one word, one reason, follow | Toh comment karo BOSS, skill ke liye! Aur follow karo, agla sawaal aapka! |

The last half second falls back into the false picture of the first frame, so the film loops.

## How they talk

**The asker** (Dadi, a child, a customer, a shopkeeper) is the viewer. She does not ask for information, she protects something: her tea, her stove, her money.

- 2 to 7 words a line, 4.5 on average. Three of four lines are questions.
- Starts with a sound: Haaye Ram, Arre, Hain, Aur.
- Repeats one word of the answer with a question mark: "America?"
- Never says a fact. She gets the jokes.

**The expert** (Gora) is delighted by the world and a little too proud.

- 6 to 13 words, only the number and the secret may be longer.
- Fact first, no introduction: "Jung!", then the sentence.
- Says "aap" and "aapki". Everything is about the viewer's house.
- Gets interrupted at the latest after 4.6 seconds.

**Both:** spoken Hinglish, present tense, exclamation marks, one idea in each sentence. If a line can be understood without the picture, make it shorter.

## A feeling for every line

Two neighbours never share a feeling. It goes into `feel` in script.json and from there into square brackets for the voice engine.

whisper, shock, laugh, serious, worried, intense, panic, confident, amazed, fast, suspicious, proud, relieved, curious, mischievous, thrilled, excited

Three turns matter most: **laugh to serious** at the trouble, **panic to confident** at the way out, **suspicious to relieved** at the price.

## Rhythm in numbers

Measured on the model: 40.2 s, 17 lines, 134 words, 3.3 words a second, 0.035 s between speakers, no pause over 0.1 s inside a line. The asker has 8 lines but only 27 % of the time. A question every 4.9 s. Trouble at 8.0 s. Personal loss at 13.4 s. Three numbers on screen in the whole film.

| Length | Take |
|---|---|
| 35-45 s | all 17 beats |
| 22-30 s | `--short`: without doubt, secret-question, secret, wish |
| 60-90 s | repeat trouble, why, cause, stake, way-out once with a bigger loss; still one secret |
| 3 min and more | one false world opens every chapter, the secret is paid once at the end |

## Other kinds of content

The shape stays, the people and the tone change.

| Content | Asker | False picture | Trouble | The secret can be |
|---|---|---|---|---|
| Geopolitics, economy | Dadi | nature or disaster | somebody blocks, taxes, runs out | how the film was made, or a prediction to check later |
| How things work | a child who broke it | city, planet, animal | it stops working | the trick you can try at home |
| Product, app, skill | a customer who lost time | the pain as a natural disaster | the old way fails | the feature nobody knows |
| Teaching | a pupil before a test | cosmos, sea, machine | the wrong answer everybody gives | one sentence to remember |
| Money, news | a shopkeeper | big and glowing | the price moves | what to watch next week |
| History | somebody who was there (invented and labelled) | the ruin as it was | the day it ended | what is left of it today |
| **True crime, accidents, war victims** | a calm young voice | an ordinary place | what happened there | what is still not known |

For the last row: **no jokes, no screams, no "Haaye Ram"**, no callback joke. The callback becomes the same object, seen again with what we know now. The request is only "follow", never a game with the victims.

What carries the calm version:

- The false picture is beautiful and quiet, never a shock.
- **The victim is never shown.** The name is said once, with respect.
- **Two colours of truth:** one for what was measured, one for what somebody claimed. Nobody has to say "liar".
- The evidence walks through the case in clock times. One number is the proof, and it stands beside the number that should have been there.
- Silence at the moment it ends: 0.4 s without any sound.
- The verdict, and then the other side in one sentence.

Real footage works as well: cut the raw take into the same beats with Route D. The strangest three seconds go first, the question of the asker becomes a caption.

## The secret and the request

1. **Promise it by 17 % of the film**, on screen, not spoken: "END MEIN: IS VIDEO KA SECRET". One line, two seconds.
2. The secret must be worth it and **shown, not claimed**. In the model every spoken word (camera, light, motion, awaaz) opens one layer.
3. **The asker wants it first** ("Mujhe bhi chahiye!"). Then the request sounds like help.
4. **One word to comment**, in capitals, typed on screen while it is spoken. Say what they get. Then follow, with a reason that belongs to them: "agla sawaal aapka".
5. **Keep the promise.** Before posting, have the thing ready and open its link signed out.

## Honesty

- The false picture is taken away within two seconds and is never used as the title or thumbnail claim.
- Every fact has sources in `facts` or POST.md. "Band jaisa" (almost closed) instead of "band" when it was almost closed.
- No fear about things that did not happen, no real person's voice or words.
- We know why this style holds attention, we do not know yet how it performs: after posting, read the retention curve, note at which beat people leave, and correct this file.

## Checklist

- [ ] Mute it: is the first second a lie you believe?
- [ ] Is the real thing in the viewer's home, and is the bridge true?
- [ ] Read only the asker's lines. Do they tell the story of a person who loses and gets back something?
- [ ] Does every answer cause the next question?
- [ ] One comparison, one price, not more?
- [ ] Does the thing from the hook come back as a joke?
- [ ] Is the secret promised early and shown at the end?
- [ ] `script_style.py check` says "in style"?

## A fight without words (`examples/rain-pact`, 40 s)

- **Somebody small needs something in the first second:** two children, two empty vessels, a dead river. The giants in the clouds are the danger.
- **Each blow has a side effect** that only the small ones see: one drop at second 14.
- **Serious, funny, serious:** duel in the sky, then a cloud with a goat on top, then the climb to the biggest hit.
- **Silence, hit, silence.** Then rain, slowly.
- **The answer is a picture:** the enemies sit side by side and drink. The first picture comes back and means something else.
- Gods of living religions are shown with dignity: Indra stays calm, nobody loses, no blood.
