# Adverts and speed

How `examples/boss-one-nyc/` was made: one picture of a racing car became a 31 s commercial in New York. Use it for any product, not only cars.

## The advert in eight steps

| Seconds | Step | In the film |
|---|---|---|
| 0-3 | **Two wrong guesses.** The effect first, not the product | a glass of chai trembles, a signal swings: "That's not thunder. That's not the subway." |
| 3-5 | **The name bursts in** | steam, silence, one giant word, the car drives through it |
| 5-12 | **Proof in motion**, with a cocky line | "Heavy traffic on 42nd Street." "What traffic?" |
| 12 | **The world stops** | pigeons, smoke and sparks hang still; music and engine vanish |
| 12-18 | **Three things to want**, one camera move, two or three words each | "Carved in carbon. Racing green. A touch of gold." |
| 18-22 | **Release** | everything at once: bridge, sparks, open wing. No words |
| 22-28 | **The one thing it bows to.** A person, small and calm | Dadi on the zebra crossing: "Arre beta! Dheere chala!" |
| 28-31 | **Line, name, product seen whole** | "Every city has a boss." and back to the glass |

- Plant the ending in the open: the glass of the first second is Dadi's, and the car says "visit DADI" from the start.
- Say what it is. A concept film carries "Concept film. Not a real car, not a real ad." on the last picture. Do not invent test results, prices or awards.
- **Other people's brands.** A picture often shows logos of companies that did not order anything. Keep the shape, the colours and the pattern, and put the owner's own names on it. With the brand's permission the letters are one line each in the model.

## Shooting speed

1. **Speed is what the background does.** `engine/speed.js` smears the world by the distance it moved while the shutter was open and keeps the hero sharp: `LK.speed = shutter(cam, cameraBefore, carNow, carBefore, half)`. Write the camera and the car as plain functions of time, then "a moment ago" is the same function with an earlier time.
2. Shutter 1/40 s for the world, 1/64 when the car itself swings sideways. A frozen moment has none, and that contrast is the effect.
3. **Ramp.** Burst at 90 m/s, crawl at 13 for half a second, then away. The slow part is where people see the product.
4. Low lens, 30-60 cm above the road. Something close on both sides: cabs, cables, posts.
5. Wheels need two looks, sharp and smeared. A real wheel turns 30 times a second; at 30 frames it would stand still.
6. A sun straight behind the car makes shape and long shadows but eats colour. Turn down sky, haze and sun by half for those shots and add a soft light from the camera side, or a green car turns cream.
7. Smoke planes thin out near the lens and stay above the ground, or their edges show.
8. A close-up may cheat: the halo is lifted off for the driver's face. Nobody misses it for one second; everybody misses a face.
9. Engine sound: three firing pulses per turn, a rev line with gear changes, pitch falls when it passes. Speech stays in front: check with a speech recogniser.

## New York set

`studio/sets/new-york.js`: `street(K)` is West 42nd Street with the sun at its western end (Manhattanhenge: about two evenings around the end of May and two in the middle of July), cabs, shops, signals, steam pipe, a Chrysler-like tower in the east. `bridge(K)` is Brooklyn Bridge. `pigeons`, `clouds` and `cab` work alone too. Shop names are ours; no real shop or taxi company is shown.
