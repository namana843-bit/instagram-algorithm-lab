"""Platform settings. Edit here to change what the simulator and features assume.

COEF values are ASSUMPTIONS taken from the public ranking descriptions (see README),
not measured Instagram numbers. Instagram does not publish its real weights.
"""
NAME = 'Instagram'
METRICS = ['likes', 'comments', 'sends', 'saves']
UNIT = 'accounts reached'
HOOK_MAX = 125          # target length of the first line (characters)
WORDS_CENTER, WORDS_WIDTH = (45, 40)   # words count where simulated engagement peaks
HASHTAG_MAX = 5
CTA_PATTERN = '\\b(send|share|save|tag)\\b'
BASE_RATE = 9.0         # simulated weighted engagement per 1k accounts reached for a plain post
COEF = {'hook': 0.15, 'question': 0.2, 'media': 0.55, 'link': -0.05, 'words': 0.2, 'hashtags': -0.1, 'caps': -0.25, 'cta': 0.45, 'lines': 0.1, 'media_q': 0.1}
SOURCES = ['https://transparency.meta.com/features/explaining-ranking/ig-feed', 'https://transparency.meta.com/features/explaining-ranking/ig-explore']
