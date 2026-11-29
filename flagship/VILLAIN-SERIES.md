# "The Villain Was Right": a flagship series (from Gemini's hub, 29 Nov 2026)

Courtney, 29 Nov: "From Gemini for content", with a Google Doc, "Anime Channel Strategy & Production Hub"
(Drive file 1v4hNFVw6w41FFx1W5m5HxDVvyccw8tdiCBWBiADNfA4). Read in full on 29 Nov. This file is what the lane takes
from it and what it changes.

## What is in the doc

1. A position for the channel: anime through morality and philosophy, mostly villains.
2. A packaging guide: thumbnail blueprint and three title shapes.
3. A funnel: Short, then a community poll, then the long essay.
4. One full 14:30 script: "Why the Darkest Anime Villains Are Always Right".
5. A four-week calendar: Johan Liebert, Sukuna, Griffith, the Sibyl System, each with a Short and a poll.
6. Three Short scripts: Eren, Light Yagami, Pain.

## What is good, and is used

| From the doc | Why it is good | Where it goes |
|---|---|---|
| "The villain was right" as the angle | It takes a side people argue about, which is the brief's first function. It is also the shape with the biggest multiples in our own title research: a show meets a big idea ("Chainsaw Man And The Male Loneliness Epidemic", 124x on a 7K channel). | A named flagship series |
| A named, repeating series | A viewer knows what the channel is and what comes next. That is the reason to subscribe (`results/CONVERSION.md`). | Every episode says its number |
| A poll between the Short and the essay | We post none. A poll gets a reply from someone who would never comment, and it shows which side to argue. | New step on every flagship row |
| The Shorts end on a pick-a-side question, then point at the long | Already our rule; the doc's three are good models of it | Companion Shorts |
| Thumbnail: one face, strong eyes, three or four words that add to the title | Matches the locked rule that the thumbnail never repeats the title | Each package |
| One essay, one Short and one poll a week | It is the board: one row per topic | `flagship/board.csv` |

## What changes, and why

| In the doc | Changed to | Why |
|---|---|---|
| One essay covering five series (Naruto, Death Note, Attack on Titan, Monster) | **One villain an episode** | Our two best longs are one character and one claim (830 and 731 views). The doc's own three Shorts are already one villain each, and they are sharper than its long. |
| "The villain was right" | **Right about the problem, wrong about the answer** | It is the stronger argument and the honest one. "Eren was right" is a take; "Eren solved the wrong equation" is a video. It also keeps an essay about mass killing on the right side of what advertisers accept. |
| Facts stated from memory | Every one opened first | One checked on 29 Nov: Death Note's "crime down 70 percent, wars stopped" is real (Death Note Wiki, Light Yagami and New World pages), but it is over **six** years, not the doc's five. "Crime was rising before" and "99 percent of the world voted" are not in any source and are cut. |
| The essay voice ("We like to pretend that...") | His voice (`shorts/VOICE.md`) | The argument stays; the way it is said is his |
| "Let me know in the comments below... hit subscribe" | The debate question, and nothing after it | His own brief bans both lines |
| Titles with "Explained" and a question mark | Statements under 60 characters, through `packaging/title_check.py` | `TITLES.md`: 2 of 72 breakouts end in a question mark; "Explained" drags an essay |
| 12 to 20 minutes | 10 to 12 | The brief's length. It grows only if the numbers hold. |
| Pain | Goes to @talk.nojutsu | That channel's first episode is already researched as "Naruto Never Answered Pain's Question" |

## The run

Flagship 1 (Haki) is with Muse and is not part of this series. The series starts at the next flagship.

| # | Villain | Series | Working title (gate) | The side it takes |
|---|---|---|---|---|
| 1 | Light Yagami | Death Note | Light Yagami Cut Crime by 70 Percent (PASS, 36) | The number is real and the story never lets it win |
| 2 | Eren Yeager | Attack on Titan | Eren Yeager Solved the Wrong Equation (PASS, 37) | He was handed two answers and never asked who wrote the question |
| 3 | Sukuna | Jujutsu Kaisen | Sukuna Is the Only Honest Man in Jujutsu Kaisen (PASS, 47) | Everyone else lies about why they fight |
| 4 | Madara | Naruto | Madara Was Right About the Problem (PASS, 34) | The diagnosis holds; the dream does not |

All four are Shonen, so they sit inside the brief as written. The working titles are options, not his picks.

**His answer, 29 Nov:** "The flagship is whatever fucking works ... let's just see if anything works and we can go
from there." So there is no Shonen-only rule on flagships any more. Any anime or manga subject goes on the board,
seinen included, and what stays is decided by the numbers. Johan Liebert, Griffith and the Sibyl System are added as
rows. No more questions to him about which subjects are allowed.

**How "works" is read:** each flagship gets its views, average percentage viewed and subscribers gained at 48 hours
and 7 days (`results/log.csv`). After the first four are out, the best one decides the next four: same shape, same
kind of subject. A shape that does nothing twice is dropped.

## The new step: a poll

Between the Short and the essay, one poll on the channel's Posts tab: the essay's question as a two-way vote
("Light Yagami: murderer or the only one who fixed anything?"). Muse posts it; the result is quoted in the essay's
pinned comment.
