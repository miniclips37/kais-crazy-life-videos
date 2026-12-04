# TODO for Claude in Ubuntu (Kai's Crazy Life) - batch 4 (new stories 26-33)

Read pipeline/README.md first. Do everything here, then commit and push.

## Why
- Last batch's rules worked best: punchline in the FIRST second, 10-13 s, loop ending.
- Analytics check on Dec 4 couldn't run (browser offline), so this batch follows the Nov 28 findings:
  "stayed to watch" must get from ~50% to 60-70%. Openers that start ON the punchline with the character on screen win.
- James wants: MORE sound effects and more distinct voices per character.

## Rules for every video
1. First frame = the punchline image + a big 3-5 word caption. No setup line before it.
2. 10-13 seconds total. Narrator (Kai) speed about 1.3.
3. Last line loops back into the first line.
4. Sound: at least 4 SFX per video (whoosh on cuts, a hit on the punchline, plus 2 that match the story), ambience bed, music bed ducked at 0.16, loudnorm -14 LUFS.
5. Voices: every non-Kai character gets their own Kokoro voice (not am_adam/Kai's voice). Never reuse the same voice for two characters in one video. Use af_bella, af_nicole, af_sarah, af_sky, am_onyx, am_michael, am_eric, bm_george, bf_emma etc.
6. Clean content, made-up story, nobody real. New pipeline file: pipeline/stories5.py (build on stories4/build3).
7. Before rendering, check frames at 0 s / middle / end at full size.

## New stories (write the script lines yourself, keep these openers/punchlines)
26. "Grandma has MORE followers than me" (storytime) - Grandma's one cooking video got 2 million views; Kai's 400 videos got 12. Loop: "...so now I'm in HER videos."
27. "My teacher gave me homework... on my BIRTHDAY" (In this town: birthdays are school days) - Ending: the whole class sings while doing math. Loop back.
28. "My little sister sold my bike for ONE cookie" (storytime) - she says it was a really good cookie. SFX: cookie crunch, cash register.
29. "My mirror gave me a 3 out of 10" (In this town: mirrors rate your outfit) - Kai changes 5 times; mirror says "still a 3". Mirror = am_onyx deep voice.
30. "The ice cream truck drove AWAY from me" (storytime) - Kai chases it for 3 blocks; it was going to his house. SFX: truck jingle, running steps.
31. "My dog got a JOB before me" (In this town: dogs work at 2) - dog is a mall greeter; brings home treats as pay.
32. "I said 'love you' to the pizza guy" (storytime) - he said it back. Loop: "We're friends now. Free garlic knots."
33. "Our snowman was taller in the morning" (In this town: snowmen grow at night) - by day 3 it's taller than the house.

Titles in meta.json: punchline first + emoji + #inthistown or #storytime + #shorts.
Descriptions: one comment question, "New Kai stories every day. Follow for Part 2.", the fiction line and the CC BY 4.0 Oculus credit (copy the exact wording used for 10-25).

## When done
git add -A && git commit -m "batch 4: stories 26-33" && git push
Then delete this TODO.md in a second commit.
