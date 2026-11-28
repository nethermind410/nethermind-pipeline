# Flagship lane (28 Nov 2026)

One topic becomes one flagship essay (10 to 12 minutes) and one companion Short that feeds it. One row per topic in
`board.csv`. The brief is `BRIEF.md`; read it first. The pictures are `SOURCING.md`: where clips and panels come from,
the quality floor and how they move.

## The board

`board.csv` uses the columns Courtney brought on 28 Nov. One row per topic, and the row is the truth for where that
topic is at.

| Column | What goes in it | Who fills it |
|---|---|---|
| Topic | The subject and the thesis in one line | Claude |
| Status | Draft, Approved for Script, Script Generated, Voiceover Generated, Rendered, Uploaded | Whoever finished the step |
| Niche | The series (Shonen only) | Claude |
| Flagship_Title | His pick, character-exact | Courtney picks; Claude records |
| Flagship_Script | Path to the package file | Claude |
| Short_Title | The companion Short's title | Claude |
| Short_Script | Path to the package file | Claude |
| Timestamps_0000 | "in package" until the build exists, then the real times from the finished video | Claude, then Muse |
| Voiceover_URL | Where the voice files are | Muse |
| Short_Render_ID | Muse's build id for the Short | Muse |
| YouTube_Video_ID | Long id, then Short id, both Private | Muse |
| Human_Approved | `topic` after tick 1, `script` after tick 2 | Claude |

Status only moves forward on a finished step. "Approved for Script" needs `Human_Approved` = topic. Nothing is voiced
until `Human_Approved` = script.

## The steps

1. **Pitch.** Claude brings topics, each with a thesis and a title that passed `packaging/title_check.py`. Row added
   as Draft.
2. **Tick 1.** Claude picks the topic and title (his call, 28 Nov: "You're the ceo I need you to decide") and tells
   Courtney. A topic or title he gives is used as given. Status: Approved for Script.
3. **Package.** Claude writes `packages/<date>-<slug>.md` from `PACKAGE-TEMPLATE.md`: all five functions of the
   brief, with the checked facts and the build sheet. Status: Script Generated.
4. **Tick 2.** Claude approves the script and sends it to him. If he rewrites it, his rewrite is used character-exact
   and its moves are added to `shorts/VOICE.md`. The timed storyboard is still approved by him before any generation.
5. **Handoff.** Claude writes the job into `HANDOFF.md`. Muse voices, builds and uploads both Private, sets the long
   as the Short's related video, and fills her columns.
6. **Read it back.** At 48 hours and 7 days Muse logs views, average percentage viewed and the two retention risks'
   timestamps in `results/log.csv`. The next pitch uses what that shows.
