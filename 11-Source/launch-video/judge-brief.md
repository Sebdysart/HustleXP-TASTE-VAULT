# Blind judge brief: launch-film frames

You are a blind judge of motion-design craft for product launch films. In `/tmp/judge-pool/` there are about 45 still frames (440 × 248 PNG), each named by a random ID. They come from several different product launch films. You do not know which film any frame comes from; do not try to find out (do not look anywhere else on disk).

Hard rules: read only `/tmp/judge-pool/` and this brief. No git, no network, no writing outside `/tmp/judge/`.

## Task
1. Look at every frame (view each image).
2. Score each one 1–10 for **premium launch-film craft**, judged as a single frame:
   - composition and focus (one clear hero object, intentional framing, negative space);
   - depth and lighting (does it read as dimensional and lit, or flat?);
   - typography (size, weight, spacing, hierarchy, readable at small size);
   - product clarity (is the product UI or message legible and the point of the frame?);
   - polish (no artifacts, crude effects, clutter, or template look).
   Use the whole scale: 5 is competent but generic; 8 is what top product studios ship; 10 is exceptional. Score before writing any comparison.
3. Return your answer as text in your final message: a table with one row per ID: `id | score | one-line reason`. Then three lines: what the best frames have in common, and the two most common weaknesses you saw.
