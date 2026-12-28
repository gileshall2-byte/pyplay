from random import choice, randint

GLYPH_WORDS = [
    'Accept', 'Open', 'Abandon', 'Adapt', 'Advance', 'After', 'Again', 'Repeat', 'All', 'Answer',
    'Attack', 'War', 'Avoid', 'Balance', 'Perfection', 'Barrier', 'Before', 'Begin', 'Being',
    'Human', 'Body', 'Breathe', 'Live', 'Capture', 'Change', 'Chaos', 'Civilization', 'Clear',
    'Clear All', 'Collective', 'Shapers', 'Complex', 'Conflict', 'Consequence', 'Contemplate',
    'Courage', 'Create', 'Creativity', 'Idea', 'Thought', 'Danger', 'Data', 'Defend', 'Destination',
    'Destiny', 'Destroy', 'Deteriorate', 'Death', 'Die', 'Difficult', 'Discover', 'Distance',
    'Outside', 'Easy', 'End', 'Enlightened', 'Enlightenment', 'Equal', 'Escape', 'Evolution',
    'Progress', 'Success', 'Failure', 'Fear', 'Field', 'Follow', 'Forget', 'Future', 'Gain', 'Grow',
    'Harm', 'Harmony', 'Peace', 'Have', 'Help', 'Hide', 'I', 'Me', 'Ignore', 'Imperfect', 'Improve',
    'Impure', 'Individual', 'Self', 'Inside', 'Not', 'Intelligence', 'Interrupt', 'Journey', 'Key',
    'Knowledge', 'Lead', 'Legacy', 'Less', 'Liberate', 'Lie', 'Link', 'Live Again', 'Reincarnate',
    'Lose', 'Message', 'Mind', 'More', 'Mystery', 'Nature', 'New', 'NZeer', 'Nemesis', 'Nourish',
    'Now', 'Present', 'Old', 'Open All', 'Osiris', 'Past', 'Path', 'Perspective', 'Portal',
    'Potential', 'Presence', 'Pure', 'Pursue', 'Question', 'React', 'Rebel', 'Recharge', 'Repair',
    'Resistance', 'Struggle', 'Restraint', 'Retreat', 'Safety', 'Save', 'Search', 'See', 'Separate',
    'Share', 'Shield', 'Simple', 'Soul', 'Speed', 'Stability', 'Stay', 'Star', 'Strong',
    'Technology','Them', 'Together', 'Truth', 'Unbounded', 'Us', 'We', 'Use', 'Victory', 'Want',
    'Weak', 'Worth', 'XM', 'You', 'Your']

for i in range(5):
    print(' '.join(choice(GLYPH_WORDS) for _ in range(randint(3, 6))))
