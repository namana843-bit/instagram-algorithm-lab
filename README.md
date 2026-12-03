# Instagram Algorithm Lab

Compare caption drafts against what Instagram says its ranking looks at, log your real posts, and train a tiny neural net on your own results.

Open `index.html` in a browser. No install, no server, nothing leaves your device (data is saved in your browser only). It never posts to Instagram.

## What is inside
1. **Draft score (0-100).** A rule-of-thumb checklist from the signals in the public sources below. It is a heuristic, not Instagram's real score.
2. **How ranking works.** A short summary of the official or public description.
3. **Editable weights** for the engagement numbers you log.
4. **Post log + tiny neural net.** Log your real posts. After 8 posts, a small 7-input neural network (one hidden layer, trained in your browser) learns which draft traits go with higher weighted engagement per 1k reach (accounts reached) for *your* account and estimates new drafts. With few posts it will be noisy.

## Honest limits
- Instagram publishes the signals it predicts, not their weights. The weights below are illustrative and editable.
- No virality guarantee. No live trend data.
- The neural net learns only from your own logged posts, not from Instagram data.

## Sources
- [Instagram Feed AI system](https://transparency.meta.com/features/explaining-ranking/ig-feed)
- [Instagram Reels Chaining AI system](https://transparency.meta.com/features/explaining-ranking/ig-reels-chaining/)
- [Instagram Explore](https://transparency.meta.com/features/explaining-ranking/ig-explore)
- [Instagram Stories](https://transparency.meta.com/features/explaining-ranking/ig-stories)
